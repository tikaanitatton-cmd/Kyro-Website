---
description: Two-pass loudness normalisation to a platform target
argument-hint: [file] [youtube|social|podcast]
---
Ground rules: work on copies, never overwrite originals. Write outputs to ./edit-out/ and version them (v1, v2). Ask before sending any media off this machine and never upload or publish without the human saying so. Use the installed skills named below if present; otherwise follow the steps here.

Task: loudnorm for: $ARGUMENTS

Targets: YouTube/social -14 LUFS, true peak -1 to -1.5 dBTP; podcast audio and courses -16 LUFS. Pass 1 measure, pass 2 apply with measured_* values and linear=true. Normalise by loudness, never by peak, and measure the exact file you will upload. Report before/after.

Related skills: audio-cleanup.
