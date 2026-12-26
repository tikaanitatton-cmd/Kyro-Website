#!/usr/bin/env python3
"""Produce word-level timings (words.json) for captions and kinetic text.
  words.py whisper audio.wav words.json [--model base.en] [--lang en]   # real timings (needs faster-whisper; model downloads once)
  words.py estimate "script text" words.json --dur 24 [--start 0.3]   # no audio yet: syllable-weighted estimate
  words.py retime   words.json words.out.json --offset 0.12            # shift all timings (audio-visual sync trim)
words.json = [{"w":"Your","s":0.30,"e":0.52}, ...]   (seconds)
Run: python3 -I words.py ...
"""
import sys, json, re
a = sys.argv[1:]
if len(a) < 3: print(__doc__); sys.exit(1)
def opt(n, d=None): return a[a.index('--' + n) + 1] if '--' + n in a else d
def syl(w):
    w = re.sub(r'[^a-z]', '', w.lower()); 
    if not w: return 1
    n = len(re.findall(r'[aeiouy]+', w)); n -= w.endswith('e') and not w.endswith('le') and n > 1
    return max(1, n)
if a[0] == 'whisper':
    from faster_whisper import WhisperModel
    m = WhisperModel(opt('model', 'base.en'), device='cpu', compute_type='int8')
    segs, _ = m.transcribe(a[1], word_timestamps=True, language=opt('lang', 'en'), vad_filter=True)
    out = [{'w': w.word.strip(), 's': round(w.start, 3), 'e': round(w.end, 3)} for s in segs for w in s.words]
elif a[0] == 'estimate':
    words = a[1].split(); dur = float(opt('dur')); start = float(opt('start', 0.3))
    # weight = syllables + pause bonus after punctuation
    wt = [syl(w) + (1.2 if re.search(r'[.!?]$', w) else .6 if re.search(r'[,;:]$', w) else 0) for w in words]
    tot = sum(wt); t = start; out = []; usable = dur - start - 0.2
    for w, x in zip(words, wt):
        d = usable * x / tot; core = d * (0.85 if x > syl(w) else 1)
        out.append({'w': w, 's': round(t, 3), 'e': round(t + core, 3)}); t += d
elif a[0] == 'retime':
    off = float(opt('offset', 0)); out = [dict(x, s=round(x['s'] + off, 3), e=round(x['e'] + off, 3)) for x in json.load(open(a[1]))]
else: print(__doc__); sys.exit(1)
json.dump(out, open(a[2], 'w'), indent=1); print(len(out), 'words ->', a[2])
