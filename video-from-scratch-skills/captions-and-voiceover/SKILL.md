---
name: captions-and-voiceover
description: Get voiceover audio and word-level timings for a from-scratch video, then show captions or kinetic text in sync. Use when a video needs narration, burned-in captions, word-by-word highlights, or text timed to speech. Covers recorded VO, approved TTS, local fallbacks, Whisper word timestamps, estimated timings, and sync trimming.
---

# Captions and voiceover

## Voice options (in order)
1. **Human recording** from the client: best; trim silence, then process.
2. **Approved TTS service** (ElevenLabs, OpenAI TTS, etc.): paid and uploads the script to a third party. Ask the user first and use only a key they supplied. Never spend credits unasked.
3. **Local TTS** (`scripts/tts.sh`): `piper` (free neural voices, download a model) is passable for drafts; `espeak-ng` is robotic and only for locking timing. Say so when delivering: a placeholder voice is not a finished voice-over.
4. **No voice**: design for sound-off (big captions + music + SFX). Many social videos work this way.

## Word timings (`scripts/words.py`)
- `words.py whisper audio.wav words.json` : real timings via faster-whisper (downloads a model on first use). **Not verified in the authoring container** (a PyAV version mismatch broke the import there); if it errors, `pip install -U av faster-whisper` or use openai-whisper / whisper.cpp, then convert to `[{"w","s","e"}]`.
- `words.py estimate "script" words.json --dur 24` : syllable-weighted estimate with pauses on punctuation. Verified. Good enough for placeholder timing; replace with real timings once audio exists.
- `words.py retime in.json out.json --offset 0.12` : nudge everything. Captions that lead audio by about 60-120 ms feel in sync; lagging captions feel wrong.

## Showing captions (engine.js timeline)
```html
<div id="caps"></div>
<script src="../scripts/captions.js"></script>
<script>
  const words = /* paste words.json */;
  T.on(Captions({words, el:'#caps', maxWords:3, maxChars:18}));
</script>
```
Style: `#caps{position:absolute;left:90px;right:150px;top:1180px;text-align:center;font:800 84px Inter}` `.cw{color:#fff;text-shadow:0 4px 16px #000a}` `.cw.on{color:var(--accent)}`.

## Caption rules
- 2-4 words per line, max about 18 characters, break on punctuation; never a single orphan "the".
- Size: 72-96 px on a 1080-wide frame, weight 800, 2 lines max, outline or shadow for any background.
- Keep inside the safe zone (above y 1440, left of x 930 on 9:16).
- Caption the spoken words exactly (spelling matters: names, suburbs, product names). Emphasise one keyword per line with the accent colour, not several.
- Hard-burned captions for social; also export an `.srt` when the video will be uploaded (platforms index it): group words into lines of at most 42 characters.

## Processing a recorded VO
`ffmpeg -i vo.wav -af "highpass=f=80,afftdn=nf=-25,acompressor=threshold=-18dB:ratio=3,loudnorm=I=-16:TP=-1.5" -ar 48000 vo_clean.wav`. The mix script handles final loudness; do not normalise twice to -14.

## Sync check
Render a 5 s preview with audio, extract frames at word starts, and confirm the highlighted word matches. Any drift grows: if words are late at the end but right at the start, the audio sample rate or fps is mismatched (force 48 kHz and constant fps).
