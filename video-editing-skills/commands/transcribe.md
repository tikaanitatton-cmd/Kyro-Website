---
description: Word-level local transcript (JSON + SRT), reused by every later step
argument-hint: [file] [language]
---
Ground rules: work on copies, never overwrite originals. Write outputs to ./edit-out/ and version them (v1, v2). Ask before sending any media off this machine and never upload or publish without the human saying so. Use the installed skills named below if present; otherwise follow the steps here.

Task: transcribe for: $ARGUMENTS

Transcribe locally with faster-whisper (word_timestamps=True, vad_filter=True). Extract audio first: ffmpeg -i FILE -vn -ac 1 -ar 16000 edit-out/audio.wav. If decoding errors appear, pass the audio as a numpy float32 array instead of a path. Save edit-out/transcript.json (words with start/end/prob), transcript.srt and transcript.txt. Mark words under 0.6 probability and every proper noun for human check. Never send audio to a cloud service without asking.

Related skills: ffmpeg-editing, caption-styling.
