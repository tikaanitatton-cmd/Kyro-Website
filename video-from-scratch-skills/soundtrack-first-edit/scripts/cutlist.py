#!/usr/bin/env python3
"""Turn an analysis + a chosen window into a beat-locked cut list for the video.
Usage: cutlist.py analysis.json --start 14.988 --dur 15 [--shots 8] [--pattern 4,2,2,2,2,2,1,1] [--offset 0] > cuts.json
Cut times are RELATIVE to the window start and snapped to beats. --pattern = beats per shot (repeats/truncates to fill).
Also outputs: hook_hit (first strong onset), drop (relative time of the drop if any), kick_times (onsets for SFX/flash sync).
"""
import sys, json
a = sys.argv[1:]
def opt(n, d): return type(d)(a[a.index('--' + n) + 1]) if '--' + n in a else d
d = json.load(open(a[0])); st = opt('start', 0.0); dur = opt('dur', 15.0); off = opt('offset', 0.0)
pat = [int(x) for x in opt('pattern', '4,2,2,2,2,2,1,1').split(',')]
beats = [b + off - st for b in d['beats'] if st - 0.01 <= b + off < st + dur]
if not beats: sys.exit('no beats in window')
cuts = [0.0]; i = 0; k = 0
while True:
    i += pat[k % len(pat)]; k += 1
    if i >= len(beats): break
    cuts.append(round(beats[i], 3))
cuts = [c for c in cuts if c < dur - 0.3]
drop = next((round(x - st, 3) for x in d['drops'] if st <= x < st + dur), None)
kicks = [round(t - st, 3) for t, s in d['onsets'] if st <= t < st + dur and s > 3.0]
print(json.dumps(dict(start=st, dur=dur, bpm=d['bpm'], beat=d['beat'], beats=[round(b, 3) for b in beats], cuts=cuts, drop=drop, hook_hit=kicks[0] if kicks else 0.0, kick_times=kicks), indent=1))
