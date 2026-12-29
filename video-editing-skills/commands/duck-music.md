---
description: Duck music under speech
argument-hint: [video] [music file]
---
Ground rules: work on copies, never overwrite originals. Write outputs to ./edit-out/ and version them (v1, v2). Ask before sending any media off this machine and never upload or publish without the human saying so. Use the installed skills named below if present; otherwise follow the steps here.

Task: duck-music for: $ARGUMENTS

Mix music roughly 15-25 dB under the voice and sidechain-duck it under every spoken line: sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400. Change music at section boundaries, not mid-sentence. Fade the music tail 1-2 s at the end. Check on phone speakers and headphones.

Related skills: audio-ducking.
