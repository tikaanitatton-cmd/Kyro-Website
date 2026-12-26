---
name: video-editing-playbook
description: Consensus rules and sourced numbers for editing long-form (YouTube, podcast, talks, tutorials) and short-form (Reels, TikTok, Shorts, UGC ads) video, plus audio, captions, colour, export and QC. Use before planning or reviewing any video edit, or when choosing which specialised editing skill to use.
---

# Video editing playbook

Read the quick reference below first. For depth, open the matching reference file (they tag every rule with its source skill and show where sources disagree). Numbers are starting defaults, not laws: check against the creator's own retention data. Never upload or publish without the human saying so, and ask before sending media off the machine.

References: `references/long-form.md`, `references/short-form.md`, `references/technical.md`, `references/motion-graphics.md`, `references/extra-techniques.md`, `references/skill-catalog.md` (all skills and what they do), `references/safety-notes.md`.


## 1. Universal workflow (every video)
1. Ask first: goal, platform, length, audience, the title/thumbnail promise, anything private or legally sensitive, spellings of names.
2. Probe and triage footage (resolution, fps, rotation, variable frame rate), look at contact sheets, group retakes.
3. Transcribe once at word level; reuse it. Snap cuts to real silence in the waveform, not to Whisper word end-times.
4. Story first (hook, sections, payoff), then rough cut, then pacing, then B-roll/angles, then audio, then graphics/captions, then colour, then export.
5. Do duration-changing edits before captions and timed overlays.
6. Review a draft (half-size) before the full-resolution render. Version every output. Never upload or publish unless the human says so.

## 2. Long-form (YouTube, podcast, talk, tutorial)
- Hook: promise on screen/audible by 0:20 to 0:30; no channel intro or greeting; first frame confirms the thumbnail promise.
- Re-engage: a new beat by about 3:00 and 6:00, then roughly every 1 to 3 minutes; plan a re-hook around 40 to 60% of runtime.
- Visual change: at least every 5 to 20 s in talking stretches (genre dependent); average shot 3 to 6 s for talking head plus B-roll; vary rhythm, uniform pacing is the failure mode.
- Pauses: collapse pauses over roughly 0.4 to 0.6 s to roughly 0.2 to 0.3 s; keep 150 to 300 ms of room around speech; keep deliberate pauses before punchlines (600 to 900 ms); podcasts and interviews tolerate longer gaps (up to about 0.9 s).
- Retakes: keep the last fluent take. Automatic mistake detection must be review-gated (emphatic repetition looks like a stutter).
- Hide jump cuts by rotating: punch-in 1.10 to 1.20x, cutaway, other angle, short dissolve. Never the same punch-in twenty times.
- J/L cuts: lead or lag 0.3 to 1 s; never leave digital silence at a join, lay room tone.
- B-roll: starts on or just before the word it illustrates; must show exactly what is said; if nothing fits, leave it out; any stretch over about 15 s with none needs a reason.
- Multicam: switch only on real speaker change, hold at least 2 s (default about 4 s), wide shot for crosstalk or laughter, match camera colour first.
- Chapters: first at 00:00, at least 3, each at least 10 s. End within seconds of the payoff; no long outro.
- Ethics: never splice words into a statement the person did not make; disclose sponsored or free product; blur private data on screen; credit borrowed clips.

## 3. Short-form (Reels, TikTok, Shorts, UGC ads)
- One idea per short. Hook is a visual plus a line on frame one, by about 1 to 3 s, specific to the footage. No greeting, no logo intro, no fade from black.
- Length sweet spot about 20 to 40 s (15 to 60 s range); a tight 25 s beats a padded 55 s. Check platform caps live; they change.
- Structure (percent of length): hook 0 to 6%, setup to about 18%, body one idea per beat of 3 to 6 s, payoff to about 92%, last 2 s one CTA or loop back. End on the payoff.
- Change something every about 1.5 to 4 s (cut, punch-in, B-roll, caption pop); average shot about 1.5 to 3 s; punch-in about 1.07 to 1.12x, not closer than about 2.4 s apart; keep face-only shots a minority.
- Sound-off by default: burn captions and put the hook in text by frame one.
- Captions: word-level timestamps from real transcription, 1 to 4 words per caption, one accent colour on the active word, never over the face, fix names and numbers by hand.
- Safe zone (1080x1920): keep text and faces roughly between 13% and 75% of height and out of the right 13 to 14%; design to the stricter union of TikTok, Reels and Shorts.
- Clip-mining from long video: score candidates (hook, retention, value, shareability, standalone sense), snap boundaries to silence, pad about 0.15 to 0.3 s, never start on a sentence that begins with "so/and/for example".
- Ads: build a test matrix (3 to 5 hooks x a few bodies/CTAs), product in use within about 2 s, one next action, only facts supplied by the client.

## 4. Audio
- Order: diagnose, clean (high-pass about 80 Hz, light denoise or dereverb), level, EQ and compress, music with ducking, SFX, master.
- Loudness: -14 LUFS integrated, true peak -1 to -1.5 dBTP for YouTube and social; -16 LUFS for podcast audio and courses; measure the exact file you will upload with a two-pass loudnorm; normalise by loudness, never by peak.
- Music under speech: roughly 15 to 25 dB below the voice, ducked under every spoken line (sources give 8 to 28 dB depending on genre); change music at section boundaries.
- SFX: sparse and aligned to the visual hit (within about 2 frames); none in conversations, talks or documentaries.
- Cuts: short equal-power fades (10 to 30 ms) at every cut, no clicks, room tone under gaps.

## 5. Captions and accessibility
- Max 2 lines per cue, about 32 characters per line for vertical (42 landscape), reading speed up to about 17 to 20 characters per second, cue 1 to 6 s, break at clause boundaries.
- Burn in for social; also ship SRT/VTT sidecar. Long-form YouTube normally uses a sidecar, not burned-in captions.
- Never invent caption text. No transcript, no captions.

## 6. Colour and finishing
- Correct exposure and white balance, match shots and cameras, then apply one restrained look. Skin tones first. Accurate colour for UI and product. Stabilise only within a small crop budget.

## 7. Export (verify platform limits before delivering)
- Master 16:9 1920x1080 (or 4K for long-form finals), 9:16 1080x1920 for vertical; H.264 8-bit yuv420p, BT.709, AAC 48 kHz, MP4 with faststart; match timeline frame rate.
- Typical vertical targets: YouTube Shorts about 12 Mbps, Reels about 4.5 to 5 Mbps, TikTok up to about 10 Mbps. YouTube 1080p about 8 Mbps, 4K about 35 to 45 Mbps.
- Strip metadata (phone clips carry GPS). Check with a tool: duration, resolution, audio present, loudness, black frames, silence.

## 8. QC before delivery
Listen across every join; frame-check the opening, every seam and the end; no clipped words; no clicks; text readable at phone size; no private data on screen; claims and prices supplied by the client; loudness within about +/-1 LU of target; file plays; versioned filename.

## 9. Habits that separate good from great (recurring across the sources)
- Evidence over taste: detection is evidence, not permission to delete; a human gate on irreversible choices.
- Fewer, better moves: one idea per graphic, held long enough to read; restraint beats effects on every cut.
- Match picture to words, not the other way round.
- Test hooks: make 3 openings from the same truthful footage and compare; measure retention after publishing and feed it back.
- Say what was not verified.
