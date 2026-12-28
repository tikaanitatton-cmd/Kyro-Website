#!/usr/bin/env bash
# Composite the Blender frames + the HTML HUD/captions overlay (+ your audio) into the final MP4.
#   bash compose.sh <beauty_dir> <overlay_dir> <out.mp4> [audio.wav|mp3]
# beauty_dir = blender/render/beauty (0000.png ...), overlay_dir = transparent PNGs from  render.js ... --seq <dir>
set -euo pipefail
B=${1:?beauty dir}; O=${2:?overlay dir}; OUT=${3:?out.mp4}; A=${4:-}
FPS=30
INP=(-framerate $FPS -i "$B/%04d.png" -framerate $FPS -i "$O/%04d.png")
FILT="[0:v]scale=1080:1920:flags=lanczos,eq=saturation=0.92:contrast=1.04,noise=alls=6:allf=t+u,format=rgba[bg];[1:v]scale=1080:1920,format=rgba[fg];[bg][fg]overlay=shortest=1,format=yuv420p[v]"
if [ -n "$A" ]; then
  ffmpeg -y -loglevel error "${INP[@]}" -i "$A" -filter_complex "$FILT" -map "[v]" -map 2:a -af "volume=-1.4dB" \
    -c:v libx264 -preset slow -crf 16 -c:a aac -b:a 224k -ar 48000 -shortest -movflags +faststart "$OUT"
else
  ffmpeg -y -loglevel error "${INP[@]}" -filter_complex "$FILT" -map "[v]" -c:v libx264 -preset slow -crf 16 -movflags +faststart "$OUT"
fi
echo "wrote $OUT"
