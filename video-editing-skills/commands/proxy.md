---
description: Make half-size proxies and a draft render for fast review
argument-hint: [file] [fps]
---
Ground rules: work on copies, never overwrite originals. Write outputs to ./edit-out/ and version them (v1, v2). Ask before sending any media off this machine and never upload or publish without the human saying so. Use the installed skills named below if present; otherwise follow the steps here.

Task: proxy for: $ARGUMENTS

ffmpeg -i FILE -vf scale=-2:540 -c:v libx264 -preset veryfast -crf 24 -c:a aac -b:a 128k edit-out/proxy_FILE.mp4
Edit against proxies, keep a mapping to the originals, and only render full resolution at the end. Always review a half-size draft before the final render.

Related skills: ffmpeg-editing.
