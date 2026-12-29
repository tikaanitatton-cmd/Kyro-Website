---
description: List scene changes and silences with timecodes
argument-hint: [file]
---
Ground rules: work on copies, never overwrite originals. Write outputs to ./edit-out/ and version them (v1, v2). Ask before sending any media off this machine and never upload or publish without the human saying so. Use the installed skills named below if present; otherwise follow the steps here.

Task: scene-detect for: $ARGUMENTS

Scenes: ffmpeg -i FILE -vf "select='gt(scene,0.3)',showinfo" -f null - 2>&1 | grep pts_time
Silences: ffmpeg -i FILE -af silencedetect=noise=-35dB:d=0.4 -f null - 2>&1 | grep silence_
Merge into edit-out/map.md: one timeline with scene starts and silence spans. Use real silence from the waveform, not Whisper word end-times, when choosing cut points.

Related skills: ffmpeg-editing.
