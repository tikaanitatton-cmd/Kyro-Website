---
description: Measure loudness, noise floor, clipping and problems
argument-hint: [file]
---
Ground rules: work on copies, never overwrite originals. Write outputs to ./edit-out/ and version them (v1, v2). Ask before sending any media off this machine and never upload or publish without the human saying so. Use the installed skills named below if present; otherwise follow the steps here.

Task: audio-diagnose for: $ARGUMENTS

Run: ffmpeg -i FILE -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - and astats for peak/noise floor. Report integrated LUFS, true peak, LRA, noise floor, clipping, hum, reverb, sibilance and sudden level jumps. Recommend the order: clean, level, EQ and compress, music, SFX, master.

Related skills: audio-cleanup.
