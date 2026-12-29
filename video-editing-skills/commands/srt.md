---
description: Export clean SRT/VTT sidecars and check the limits
argument-hint: [transcript path] [vertical|landscape]
---
Ground rules: work on copies, never overwrite originals. Write outputs to ./edit-out/ and version them (v1, v2). Ask before sending any media off this machine and never upload or publish without the human saying so. Use the installed skills named below if present; otherwise follow the steps here.

Task: srt for: $ARGUMENTS

Rules: max 2 lines per cue, ~32 characters per line vertical (42 landscape), reading speed up to ~17-20 characters/s, cue length 1-6 s, break at clause boundaries. Report any cue that breaks a limit and fix it. Long-form YouTube normally uses a sidecar, not burned-in captions.

Related skills: accessibility-pack.
