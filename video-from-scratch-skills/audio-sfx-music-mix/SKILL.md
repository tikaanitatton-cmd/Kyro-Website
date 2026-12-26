---
name: audio-sfx-music-mix
description: Build the soundtrack for a from-scratch video with no stock audio. Synthesize royalty-free SFX (whoosh, hit, click, pop, riser, ding) and a simple music bed with numpy, then mix voice, music and SFX with auto-ducking and loudness normalisation using ffmpeg. Use whenever a video needs sound design or a final audio mix.
---

# SFX, music and mix

## Tools (`scripts/`, verified)
```bash
python3 -I synth.py kit sfx/                      # whoosh hit click pop riser ding swell (.wav, 48k)
python3 -I synth.py bed bed.wav --dur 30 --bpm 96 --key A --mood warm   # warm | bright | tense
python3 -I mix.py final.wav --dur 30 --vo vo.wav --music bed.wav --music-db -22 --sfx cues.json --lufs -14
```
`cues.json`: `[{"file":"sfx/whoosh.wav","t":0.2,"db":-10}, ...]` where `t` = seconds from the start (match the storyboard). Needs numpy and ffmpeg; no downloads, no licences. Synth tracks are simple but clean and legally yours; for premium music use licensed audio the client supplies.

## Where to put SFX
- Whoosh: 0.1-0.2 s *before* a text/scene motion lands (sound leads picture).
- Hit/thud: on the number reveal, logo land, or beat drop.
- Pop/click: UI-style elements and each word of a kinetic line (keep very quiet, -18 dB or lower).
- Riser: 1-2 s before the CTA or reveal, ending exactly on the hit.
- Ding: success/CTA moment. One per video.
Rule: no more than one SFX per 0.4 s; silence between is part of the design.

## Mix levels (starting points)
| Layer | Level |
|---|---|
| Voice | loudest; compressed (ratio 3:1) |
| Music under voice | -22 dB, ducked a further 6-10 dB by the voice (sidechain) |
| Music with no voice | raise about 6 dB |
| SFX | -8 to -14 dB; hits can be -6 |
Targets: **-14 LUFS integrated** for Reels/TikTok/Shorts/YouTube, -16 for podcasts and long talks, true peak at or below -1.5 dBTP. The script runs `loudnorm` (aimed 1 LU hot) then a hard limiter at about -2.4 dBFS (AAC encoding adds overshoot), so the final lands near target; single-pass can still be 1-2 LU off, so always verify.

## Verify
`ffmpeg -i final.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:"`. If more than 1.5 LU from target, run the two-pass loudnorm (measure, then apply `measured_I/TP/LRA/thresh` values).
Measured on the shipped example: about -14.5 LUFS, peak about -1.3 dBFS (an unlimited AAC encode of the same mix peaked at 0.0 dBFS: always keep the limiter, and keep `level=disabled` on alimiter or it re-normalises back up).

## Attach audio to video
Render with `render.js --audio final.wav`, or `ffmpeg -i video.mp4 -i final.wav -c:v copy -c:a aac -b:a 192k -shortest out.mp4`.

## Music choice
Match energy to the offer: premium detailing/PPF 85-100 BPM warm minor; promo/sale 110-125 bright major; tense problem-reveal 90 tense then switch to bright at the offer. Keep the bed simple so the voice owns the mid frequencies (cut 300-3000 Hz by 3 dB on music if the voice is buried).
