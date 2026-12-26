---
name: soundtrack-first-edit
description: Build a scroll-stopping short video AROUND a supplied music track instead of adding music afterwards. Analyses the track (BPM, beats, bars, drops, strong onsets, best 15-30 s window), proves the beat grid with a click preview, produces a beat-locked cut list, then drives cuts, hits, flashes, text and motion from the music. Use whenever the user supplies a song or says to build the video around the soundtrack.
---

# Soundtrack-first edit

The track is the timeline. Choose the moment, lock the beat grid, then design every cut, text hit and camera move on the grid. Rights: only use tracks the user owns or has licensed for ads; for paid ads on Meta/TikTok use platform-cleared or commercially licensed music, since popular songs are often blocked or muted. Ask when unsure; never download music yourself.

## Steps
1. **Get the file** (mp3/wav/m4a/flac) from the user's upload or a repo folder. Never fetch commercial tracks from the web.
2. **Analyse** (`scripts/analyze_track.py track.mp3 an.json --window 15`): BPM, first beat, bars, drops, onsets, and the 5 best windows (strong opening hit, a build, a drop inside the window, high sustained energy). Tempo is accurate to about 0.5 BPM on clear tracks; offset can be off by 20-50 ms, and half/double-time is possible on sparse tracks.
3. **Prove the grid**: `scripts/click_preview.py track.mp3 an.json clk.wav --start S --dur 12` and listen/inspect (clicks must land on kicks; high click = bar start). Wrong? Try the next window, or pass `--offset` (add the same offset to the video's cut times).
4. **Pick the window**: for ads 15-20 s. Start on a bar line, ideally with a hit or riser tail so frame 1 has a sound event. Cut the audio with a 0.25 s fade-in only if the start is not a transient; end on a bar line with a natural stop or a 0.4 s fade.
5. **Cut list** (`scripts/cutlist.py an.json --start S --dur 15 --pattern 4,2,2,2,2,2,1,1`): beats per shot; slow-to-fast pattern gives a built-in accelerando. Returns `cuts`, `drop`, `hook_hit`, `kick_times`.
6. **Storyboard to the music**: hook inside the first hit (0-1.5 s), build = shots getting shorter, **drop = the hero reveal / biggest visual change / CTA tease**, outro = CTA over the last bar.
7. **Drive visuals from the grid** in `engine.js`: pass `cuts`, `kick_times`, `beats` into the page and compute everything from them: flash and screen-shake on kicks (decay 0.15-0.25 s), zoom pulses on every beat (scale 1.00 to 1.03, ease out), text word hits on beats/onsets, scene changes on cuts, a loud visual event exactly on the drop (freeze 2 frames, flash, hard cut, text slam). Use the track's own onsets for SFX placement; layer SFX at least 10 dB under the music.
8. **Mix**: the user's track is the master. Use `mix.py` with `--music` at 0 dB offset (no ducking if there is no VO), SFX -14 to -10 dB, then normalise to -14 LUFS, true peak under -1.5 dBTP. Do not re-encode the track more than once.
9. **QA** with `video-qa`, and spot-check sync: extract the frame at each cut time and the audio waveform at the same time. A cut more than 40 ms from its beat feels late.

## What makes it stop a scroll (build these in, check each)
- **Frame 1 is already an event**: bold image, text, motion and a sound hit in the first 0.3 s. No fade-in, no logo, no black.
- **A reason to stay**: an open loop in the first 2 s (before/after hint, a question, a number) that pays off at the drop.
- **Escalating cadence**: shots get shorter into the drop, then breathe, then hit the CTA.
- **One big visual idea**, repeated with variation, rather than many unrelated clips.
- **Contrast and scale**: huge type (120 px+), a bright subject on a dark scene or the reverse, a saturated accent colour used on one element per frame.
- **Motion on every frame** (push, parallax, shake, light sweep) but only one focal move at a time.
- **Loop-ability**: end frame resembles frame 1 so replays feel seamless; the last hit lands on the bar end.
- **Sound-off still works**: key words in big captions; the music adds punch for those with sound.
- **Rewatch details**: small secondary reveals (a hidden word, a second look) so a second watch finds more.

## Visual sourcing rule
Vehicles must look real: use the client's own photos and clips, or generated shots only when the user has approved generation and a spend cap. Code-drawn cars look cartoonish, and the user rejected stock photos. Use code for type, graphics, overlays, light sweeps, particles and transitions on top of real footage, not as the hero image.
