---
description: Automated QA: black frames, freezes, loudness, specs
argument-hint: [video]
---
Ground rules: work on copies, never overwrite originals. Write outputs to ./edit-out/ and version them (v1, v2). Ask before sending any media off this machine and never upload or publish without the human saying so. Use the installed skills named below if present; otherwise follow the steps here.

Task: qa for: $ARGUMENTS

Run video-from-scratch-skills/video-qa/scripts/qa.sh VIDEO qa/ and read its report: black frames, frozen frames, loudness and peak, resolution/fps/duration, audio/video length mismatch. Then look at a contact sheet. State clearly what was checked (stills and levels) and what was not (real playback).

Related skills: video-qa.
