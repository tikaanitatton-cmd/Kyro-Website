---
description: Build a deterministic HTML/JS video scene and render it
argument-hint: [idea] [duration] [format]
---
Ground rules: work on copies, never overwrite originals. Write outputs to ./edit-out/ and version them (v1, v2). Ask before sending any media off this machine and never upload or publish without the human saying so. Use the installed skills named below if present; otherwise follow the steps here.

Task: html-video for: $ARGUMENTS

Use video-from-scratch-skills/html-video-engine: a page exposing window.__seek(t), __ready and __duration. Render: node html-video-engine/scripts/render.js scene.html out.mp4 --fps 30. For three.js pages serve the folder over http and render in parallel chunks (--from/--to). Review stills before the full render.

Related skills: video-from-scratch, html-video-engine.
