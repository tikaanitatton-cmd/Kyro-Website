---
description: Shrink a file to a size cap without wrecking it
argument-hint: [video] [max MB]
---
Ground rules: work on copies, never overwrite originals. Write outputs to ./edit-out/ and version them (v1, v2). Ask before sending any media off this machine and never upload or publish without the human saying so. Use the installed skills named below if present; otherwise follow the steps here.

Task: compress for: $ARGUMENTS

Compute the target bitrate from duration and the cap (reserve audio), two-pass x264, keep resolution unless needed. Verify the output size and check a contact sheet for blocking in dark areas.

Related skills: ffmpeg-editing.
