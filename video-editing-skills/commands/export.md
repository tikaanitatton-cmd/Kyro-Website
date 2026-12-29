---
description: Export with the right preset for a platform
argument-hint: [video] [youtube|reels|tiktok|shorts|web]
---
Ground rules: work on copies, never overwrite originals. Write outputs to ./edit-out/ and version them (v1, v2). Ask before sending any media off this machine and never upload or publish without the human saying so. Use the installed skills named below if present; otherwise follow the steps here.

Task: export for: $ARGUMENTS

Defaults: H.264 high profile, yuv420p, 30 fps (or source), -crf 16-20, AAC 192-256 kbps 48 kHz, -movflags +faststart, BT.709 tags. Vertical 1080x1920 for Reels/TikTok/Shorts; 1920x1080 or higher for YouTube. Loudness -14 LUFS. Check platform file-size and length caps live; they change. Report the exact command used.

Related skills: ffmpeg-editing.
