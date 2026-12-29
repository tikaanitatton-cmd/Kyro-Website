---
description: Probe media files and flag problems (VFR, rotation, odd codecs)
argument-hint: [file or folder]
---
Ground rules: work on copies, never overwrite originals. Write outputs to ./edit-out/ and version them (v1, v2). Ask before sending any media off this machine and never upload or publish without the human saying so. Use the installed skills named below if present; otherwise follow the steps here.

Task: probe for: $ARGUMENTS

For each file run: ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,avg_frame_rate,pix_fmt,sample_rate,channels:stream_tags=rotate:format=duration,bit_rate -of json FILE
Report a table. Flag: variable frame rate (r_frame_rate != avg_frame_rate), rotation tags, mixed fps/resolution/sample rates, 10-bit or HDR, missing audio, very high bitrate. Recommend fixes (e.g. ffmpeg -i in -vsync cfr -r 30 out.mp4) but do not apply them without asking.

Related skills: ffmpeg-editing.
