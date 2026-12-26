#!/usr/bin/env python3
"""Synthesize royalty-free SFX and a simple music bed with numpy only (no downloads, no licences).
Usage:
  synth.py sfx   <whoosh|hit|click|pop|riser|ding|swell> out.wav [--dur 0.6]
  synth.py bed   out.wav --dur 30 [--bpm 96] [--key A] [--mood warm|tense|bright]
  synth.py kit   outdir          # writes the whole SFX kit at once
All output: 48 kHz mono 16-bit WAV, peak-normalised to about -3 dBFS. Run with: python3 -I synth.py ...
"""
import sys, wave, math
import numpy as np
SR = 48000
def save(path, x):
    x = np.asarray(x, dtype=np.float64)
    x = x / (np.max(np.abs(x)) + 1e-9) * 0.7
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype('<i2').tobytes())
def t_(d): return np.linspace(0, d, int(SR * d), endpoint=False)
def env(n, a=0.005, r=0.1):
    e = np.ones(n); na = max(1, int(a * SR)); nr = max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na); e[-nr:] = np.linspace(1, 0, nr) if nr < n else e[-nr:]
    return e
def lowpass_sweep(x, f0, f1):
    # one-pole low-pass with swept cutoff
    y = np.zeros_like(x); s = 0.0; n = len(x)
    for i in range(n):
        f = f0 + (f1 - f0) * i / n
        a = 1 - math.exp(-2 * math.pi * f / SR)
        s += a * (x[i] - s); y[i] = s
    return y
rng = np.random.default_rng(7)
def whoosh(d=0.6):
    n = int(SR * d); x = rng.standard_normal(n)
    y = lowpass_sweep(x, 300, 6000)
    e = np.sin(np.linspace(0, math.pi, n)) ** 2
    return y * e
def hit(d=0.5):
    t = t_(d); f = 120 * np.exp(-t * 14) + 45
    ph = 2 * math.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-t * 7)
    click = rng.standard_normal(len(t)) * np.exp(-t * 90) * 0.5
    return body + click
def click(d=0.06):
    t = t_(d); return rng.standard_normal(len(t)) * np.exp(-t * 120) + np.sin(2 * math.pi * 1800 * t) * np.exp(-t * 90) * .6
def pop(d=0.15):
    t = t_(d); f = 900 * np.exp(-t * 25) + 200
    return np.sin(2 * math.pi * np.cumsum(f) / SR) * np.exp(-t * 28)
def ding(d=1.2):
    t = t_(d); y = sum(a * np.sin(2 * math.pi * f * t) * np.exp(-t * k) for f, a, k in ((1318, 1, 4), (1975, .5, 5), (2637, .25, 7)))
    return y
def riser(d=2.0):
    n = int(SR * d); t = t_(d); x = rng.standard_normal(n)
    y = lowpass_sweep(x, 200, 9000) * np.linspace(0.05, 1, n) ** 2
    tone = np.sin(2 * math.pi * np.cumsum(200 + 1400 * (t / d) ** 2) / SR) * 0.25 * np.linspace(0, 1, n)
    return (y + tone) * env(n, 0.01, 0.02)
def swell(d=2.0):
    t = t_(d); e = np.sin(np.linspace(0, math.pi, len(t))) ** 2
    return sum(np.sin(2 * math.pi * f * t) for f in (110, 164.8, 220, 277.2)) * e
SFX = dict(whoosh=whoosh, hit=hit, click=click, pop=pop, riser=riser, ding=ding, swell=swell)
NOTE = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
def bed(dur, bpm=96, key='A', mood='warm'):
    root = 110 * 2 ** ((NOTE[key] - 9) / 12)
    prog = {'warm': [(0, 'min'), (8, 'maj'), (3, 'maj'), (10, 'maj')],
            'bright': [(0, 'maj'), (7, 'maj'), (9, 'min'), (5, 'maj')],
            'tense': [(0, 'min'), (1, 'maj'), (0, 'min'), (10, 'maj')]}[mood]
    third = {'min': 3, 'maj': 4}
    beat = 60 / bpm; bar = beat * 4; n = int(SR * dur); out = np.zeros(n)
    nb = int(math.ceil(dur / bar))
    for b in range(nb):
        semi, q = prog[b % len(prog)]; r = root * 2 ** (semi / 12)
        s = int(b * bar * SR); L = int(bar * SR); t = np.arange(L) / SR
        chord = sum(np.sin(2 * math.pi * r * 2 ** (k / 12) * t + p) for k, p in ((0, 0), (third[q], 1), (7, 2))) * 0.18
        chord *= np.minimum(1, t / 0.4) * np.minimum(1, (bar - t) / 0.4)
        bass = np.sin(2 * math.pi * r / 2 * t) * 0.35 * (0.6 + 0.4 * np.exp(-((t % beat)) * 3))
        seg = chord + bass
        # soft kick on every beat, hat on offbeats
        for k in range(4):
            o = int(k * beat * SR)
            kk = hit(0.25) * 0.5; seg[o:o + len(kk)] += kk[:max(0, L - o)][:len(kk)] if o + len(kk) <= L else kk[:L - o]
            h = rng.standard_normal(int(0.04 * SR)) * np.exp(-np.linspace(0, 1, int(0.04 * SR)) * 9) * 0.06
            o2 = int((k + .5) * beat * SR); seg[o2:o2 + len(h)] += h[:max(0, L - o2)] if o2 + len(h) <= L else h[:L - o2]
        e = min(len(seg), n - s); out[s:s + e] += seg[:e]
    fade = int(SR * 1.0); out[-fade:] *= np.linspace(1, 0, fade); out[:int(SR * .3)] *= np.linspace(0, 1, int(SR * .3))
    return out
if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(1)
    def opt(n, d): return type(d)(a[a.index('--' + n) + 1]) if '--' + n in a else d
    if a[0] == 'sfx':
        fn = SFX[a[1]]; d = opt('dur', None)
        save(a[2], fn(d) if d else fn())
    elif a[0] == 'bed':
        save(a[1], bed(opt('dur', 30.0), opt('bpm', 96), opt('key', 'A'), opt('mood', 'warm')))
    elif a[0] == 'kit':
        import os; os.makedirs(a[1], exist_ok=True)
        for k, fn in SFX.items(): save(os.path.join(a[1], k + '.wav'), fn())
    print('ok')
