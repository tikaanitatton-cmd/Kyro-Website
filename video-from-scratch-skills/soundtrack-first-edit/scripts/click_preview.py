#!/usr/bin/env python3
"""Verify beat detection by ear/eye: overlay a click on every beat (louder on bar starts) onto a window of the track.
Usage: click_preview.py track.mp3 analysis.json out.wav [--start 0] [--dur 15] [--offset 0.0]
If clicks are early/late, rerun analyze_track.py or pass --offset (seconds, add to every beat) and use the same offset in the video.
"""
import sys, json, subprocess
a = sys.argv[1:]
if len(a) < 3: print(__doc__); sys.exit(1)
def opt(n, d): return type(d)(a[a.index('--' + n) + 1]) if '--' + n in a else d
st, dur, off = opt('start', 0.0), opt('dur', 15.0), opt('offset', 0.0)
d = json.load(open(a[1])); bars = set(round(b, 3) for b in d['bars'])
fl = []; labels = ['[m]']
ins = ['-ss', str(st), '-t', str(dur), '-i', a[0]]
fl.append('[0:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=0.8[m]')
n = 0
for b in d['beats']:
    t = b + off - st
    if 0 <= t < dur:
        big = round(b, 3) in bars; ms = int(t * 1000)
        fl.append(f"sine=f={1800 if big else 1100}:d=0.04,aformat=sample_rates=48000:channel_layouts=stereo,volume={'0.9' if big else '0.5'},adelay={ms}|{ms}[c{n}]"); labels.append(f'[c{n}]'); n += 1
fl.append(''.join(labels) + f'amix=inputs={len(labels)}:normalize=0,alimiter=limit=0.9[o]')
r = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + ins + ['-filter_complex', ';'.join(fl), '-map', '[o]', a[2]], capture_output=True, text=True)
print(r.stderr or f'wrote {a[2]} with {n} clicks')
