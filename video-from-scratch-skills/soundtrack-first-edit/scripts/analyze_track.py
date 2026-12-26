#!/usr/bin/env python3
"""Analyse a music track so a video can be built AROUND it. numpy + ffmpeg only.
Usage: analyze_track.py track.(mp3|wav|m4a|flac) out.json [--window 15] [--min-start 0]
Writes JSON: bpm, beat_offset, beats[], bars[], onsets[] (strong hits), energy[] (per 0.25 s, 0-1),
sections (quiet/loud regions), drops[] (big energy jumps), and best_windows[] = the most scroll-worthy
N-second windows (strong opening hit, builds, then a drop) with start time snapped to a bar line.
Beat tracking is an estimate: ALWAYS confirm by rendering a click-track preview (see SKILL.md).
Run: python3 -I analyze_track.py ...
"""
import sys, json, subprocess, numpy as np
a = sys.argv[1:]
if len(a) < 2: print(__doc__); sys.exit(1)
def opt(n, d): return type(d)(a[a.index('--' + n) + 1]) if '--' + n in a else d
SR = 22050
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', a[0], '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
x = np.frombuffer(raw, dtype=np.float32).astype(np.float64)
if len(x) < SR * 5: sys.exit('track too short or unreadable')
dur = len(x) / SR
# --- onset strength: log-magnitude spectral flux (positive), 512 hop
N, H = 1024, 512
w = np.hanning(N); nf = 1 + (len(x) - N) // H
idx = np.arange(N)[None, :] + H * np.arange(nf)[:, None]
S = np.abs(np.fft.rfft(x[idx] * w, axis=1))
L = np.log1p(30 * S)
flux = np.maximum(0, np.diff(L, axis=0, prepend=L[:1])).sum(axis=1)
flux = (flux - flux.mean()) / (flux.std() + 1e-9); flux = np.maximum(flux, 0)
fps = SR / H
# --- tempo via autocorrelation of onset env, constrained 70-170 bpm (halve/double folded to 80-160)
ac = np.correlate(flux, flux, 'full')[len(flux) - 1:]
lo, hi = int(fps * 60 / 170), int(fps * 60 / 70)
lags = np.arange(lo, hi)
score = ac[lo:hi] / (len(flux) - lags)
# prefer metrical consistency: add half/double lag support
sc2 = score.copy()
for i, l in enumerate(lags):
    for m in (2, 0.5):
        j = int(round(l * m)) - lo
        if 0 <= j < len(score): sc2[i] += 0.5 * score[j]
best = lags[np.argmax(sc2)]
# refine with parabolic interpolation
i = int(np.argmax(sc2)); 
if 0 < i < len(sc2) - 1:
    y0, y1, y2 = sc2[i - 1], sc2[i], sc2[i + 1]; d = 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2 + 1e-12); lag = best + d
else: lag = best
bpm = 60 * fps / lag
while bpm < 80: bpm *= 2
while bpm > 160: bpm /= 2
beat = 60 / bpm
# --- phase: choose offset maximising onset energy along the grid
tt = np.arange(len(flux)) / fps
cands = np.arange(0, beat, 0.005); best_o = 0; best_v = -1
for o in cands:
    g = np.arange(o, dur, beat); k = np.clip((g * fps).astype(int), 0, len(flux) - 1)
    v = (flux[k] + 0.5 * flux[np.clip(k - 1, 0, None)] + 0.5 * flux[np.clip(k + 1, 0, len(flux) - 1)]).sum() / len(g)
    if v > best_v: best_v, best_o = v, o
off = float(best_o); beats = np.arange(off, dur, beat)
# --- downbeat: which of 4 phases has most low-frequency energy
low = np.abs(np.fft.rfft(x[idx] * w, axis=1))[:, 1:12].sum(axis=1)
bi = np.clip((beats * fps).astype(int), 0, len(low) - 1)
ph = [low[bi[k::4]].mean() for k in range(4)]; db = int(np.argmax(ph))
bars = beats[db::4]
# --- energy envelope per 0.25 s
rms = np.sqrt(np.convolve(x ** 2, np.ones(SR // 4) / (SR // 4), 'valid')[::SR // 4]); rms = rms / (rms.max() + 1e-9)
# --- strong onsets
thr = np.percentile(flux, 92); on = []
for i in range(2, len(flux) - 2):
    if flux[i] > thr and flux[i] == flux[i - 2:i + 3].max():
        t = tt[i]
        if not on or t - on[-1][0] > 0.12: on.append((round(float(t), 3), round(float(flux[i]), 2)))
# --- drops: energy jump over 1 s vs preceding 2 s
drops = []
e = rms
for i in range(8, len(e) - 4):
    before = e[i - 8:i].mean(); after = e[i:i + 4].mean()
    if after > 0.55 and after > before * 1.6:
        t = i * 0.25
        if not drops or t - drops[-1] > 6: drops.append(round(float(t), 2))
# snap drops to nearest bar
drops = [round(float(bars[np.argmin(abs(bars - d))]), 3) for d in drops]
# --- best windows: for each candidate bar start, score = opening hit + build + drop inside window + sustained energy
W = opt('window', 15.0); ms = opt('min-start', 0.0); wins = []
for b in bars:
    if b < ms or b + W > dur: continue
    s, e2 = int(b * 4), int((b + W) * 4)
    seg = rms[s:e2]
    if len(seg) < 4: continue
    hit0 = flux[int(b * fps):int((b + 0.3) * fps) + 1].max() if int(b * fps) < len(flux) else 0
    inwin = [d for d in drops if b + W * 0.25 < d < b + W * 0.8]
    score = hit0 * 0.5 + seg.mean() * 3 + (2.0 if inwin else 0) + (seg[-len(seg) // 3:].mean() - seg[:len(seg) // 3].mean()) * 2
    wins.append((float(score), round(float(b), 3), inwin))
wins.sort(reverse=True)
best_w = []
for s_, b, d in wins:
    if all(abs(b - o['start']) > W / 2 for o in best_w): best_w.append(dict(start=b, end=round(b + W, 3), score=round(s_, 2), drop_in_window=d[0] if d else None))
    if len(best_w) == 5: break
out = dict(file=a[0], duration=round(dur, 3), bpm=round(bpm, 2), beat=round(beat, 4), beat_offset=round(off, 3), downbeat_phase=db,
           beats=[round(float(b), 3) for b in beats], bars=[round(float(b), 3) for b in bars], onsets=on[:400],
           energy=[round(float(v), 3) for v in rms], drops=drops, best_windows=best_w)
json.dump(out, open(a[1], 'w'))
print(f"{a[0]}: {dur:.1f}s  bpm={bpm:.1f}  first beat={off:.3f}s  bars={len(bars)}  drops={drops[:6]}")
for w_ in best_w: print("  window", w_)
