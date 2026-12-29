---
description: Make contact sheets so you can see the footage
argument-hint: [file] [seconds per tile, default 5]
---
Ground rules: work on copies, never overwrite originals. Write outputs to ./edit-out/ and version them (v1, v2). Ask before sending any media off this machine and never upload or publish without the human saying so. Use the installed skills named below if present; otherwise follow the steps here.

Task: contact-sheet for: $ARGUMENTS

ffmpeg -i FILE -vf "fps=1/N,scale=320:-1,tile=6x6:padding=4" -frames:v 1 edit-out/contact_01.png (split into several sheets for long files). View them and describe: usable sections, retakes, bad focus/exposure, B-roll candidates, places with on-screen private data. Output a short log keyed by timecode.

Related skills: ffmpeg-editing.
