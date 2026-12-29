---
description: Stabilise shaky clips within a crop budget
argument-hint: [clip] [max crop %]
---
Ground rules: work on copies, never overwrite originals. Write outputs to ./edit-out/ and version them (v1, v2). Ask before sending any media off this machine and never upload or publish without the human saying so. Use the installed skills named below if present; otherwise follow the steps here.

Task: stabilize for: $ARGUMENTS

Two-pass vidstab: vidstabdetect then vidstabtransform with a small smoothing value; keep the crop under ~5-8%. Warn when the result looks floaty or warps. Do not stabilise footage that is meant to feel handheld.

Related skills: stabilize-clips.
