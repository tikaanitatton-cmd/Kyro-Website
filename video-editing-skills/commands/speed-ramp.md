---
description: Speed ramps and slow motion
argument-hint: [clip] [moments]
---
Ground rules: work on copies, never overwrite originals. Write outputs to ./edit-out/ and version them (v1, v2). Ask before sending any media off this machine and never upload or publish without the human saying so. Use the installed skills named below if present; otherwise follow the steps here.

Task: speed-ramp for: $ARGUMENTS

Use setpts for speed changes and minterpolate only when the source fps allows; ramp smoothly in and out around the moment. Slow motion needs 60 fps source or it will stutter. Keep audio pitch sensible (atempo) or mute with music.

Related skills: motion-graphics.
