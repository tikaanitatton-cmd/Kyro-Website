#!/usr/bin/env python3
"""Build a final mix with ffmpeg: voiceover + music bed (auto-ducked under voice) + timed SFX, loudness-normalised.
Usage: mix.py out.wav --dur 30 [--vo vo.wav] [--music bed.wav] [--music-db -22] [--sfx cues.json] [--lufs -14]
cues.json: [{"file":"sfx/whoosh.wav","t":0.25,"db":-8}, ...]   (t = seconds from start)
Loudness targets: -14 LUFS for social (Reels/TikTok/Shorts/YouTube), -16 for podcasts/long talks. True peak <= -1.5 dBTP.
Needs ffmpeg. Run: python3 -I mix.py ...
"""
import sys, json, subprocess
a = sys.argv[1:]
if not a: print(__doc__); sys.exit(1)
def opt(n, d=None): return a[a.index('--' + n) + 1] if '--' + n in a else d
out = a[0]; dur = float(opt('dur', 30)); vo = opt('vo'); music = opt('music'); mdb = float(opt('music-db', -22)); lufs = float(opt('lufs', -14))
cues = json.load(open(opt('sfx'))) if opt('sfx') else []
inputs = []; fl = []; labels = []
def add(path): inputs.extend(['-i', path]); return len(inputs) // 2 - 1
if vo:
    i = add(vo); fl.append(f'[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,highpass=f=80,acompressor=threshold=-18dB:ratio=3:attack=5:release=80,apad=whole_dur={dur}[vo]'); labels.append('[vo]')
if music:
    i = add(music)
    if vo:
        fl.append(f'[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={mdb}dB,aloop=loop=-1:size=2e9,atrim=0:{dur}[mraw]')
        fl.append('[vo]asplit[vo1][vo2]'); labels[0] = '[vo2]'
        fl.append('[mraw][vo1]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=350[mduck]'); labels.append('[mduck]')
    else:
        fl.append(f'[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={mdb+6}dB,aloop=loop=-1:size=2e9,atrim=0:{dur}[mduck]'); labels.append('[mduck]')
for n, c in enumerate(cues):
    i = add(c['file']); ms = int(c['t'] * 1000)
    fl.append(f'[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={c.get("db",-8)}dB,adelay={ms}|{ms}[s{n}]'); labels.append(f'[s{n}]')
if not labels: sys.exit('nothing to mix')
fl.append(''.join(labels) + f'amix=inputs={len(labels)}:normalize=0:duration=longest,atrim=0:{dur},loudnorm=I={lufs+1.0}:TP=-1.5:LRA=9,alimiter=limit=0.76:level=disabled[out]')
cmd = ['ffmpeg', '-y', '-loglevel', 'error'] + inputs + ['-filter_complex', ';'.join(fl), '-map', '[out]', '-ar', '48000', '-ac', '2', out]
r = subprocess.run(cmd, capture_output=True, text=True)
if r.returncode: print(r.stderr); sys.exit(1)
print('wrote', out)
