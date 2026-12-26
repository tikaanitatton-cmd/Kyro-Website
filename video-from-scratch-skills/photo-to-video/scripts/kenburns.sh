#!/usr/bin/env bash
# Turn still photos into a slow-moving video with crossfades. 
# Usage: kenburns.sh out.mp4 [--w 1080 --h 1920 --fps 30 --each 3.2 --fade 0.5] img1.jpg img2.jpg ...
# Each image gets a slow push-in (alternating push-in / push-out / pan) so nothing sits dead still.
# Use photos at least as large as the output. Crop-to-fill (no stretching, no letterbox).
set -euo pipefail
out=${1:?out.mp4}; shift
W=1080; H=1920; FPS=30; EACH=3.2; FADE=0.5
while [[ ${1:-} == --* ]]; do case $1 in --w) W=$2;; --h) H=$2;; --fps) FPS=$2;; --each) EACH=$2;; --fade) FADE=$2;; esac; shift 2; done
imgs=("$@"); n=${#imgs[@]}; [ "$n" -ge 1 ] || { echo "no images"; exit 1; }
frames=$(python3 -c "print(int($EACH*$FPS))"); inputs=(); fc=""
for i in "${!imgs[@]}"; do
  inputs+=(-i "${imgs[$i]}")   # single frame in: zoompan makes the frames (looping the input would multiply them)
  case $((i%3)) in
    0) z="min(zoom+0.0012,1.18)"; x="iw/2-(iw/zoom/2)"; y="ih/2-(ih/zoom/2)";;
    1) z="if(eq(on,1),1.18,max(zoom-0.0012,1.0))"; x="iw/2-(iw/zoom/2)"; y="ih/2-(ih/zoom/2)";;
    2) z="1.12"; x="(iw-iw/zoom)*on/$frames"; y="ih/2-(ih/zoom/2)";;
  esac
  # pre-scale 2x oversize for smooth zoompan (avoids jitter), then crop-fill
  fc+="[$i:v]scale=$((W*2)):$((H*2)):force_original_aspect_ratio=increase,crop=$((W*2)):$((H*2)),zoompan=z='$z':x='$x':y='$y':d=$frames:s=${W}x${H}:fps=$FPS,format=yuv420p,setsar=1[v$i];"
done
if [ "$n" -eq 1 ]; then fc+="[v0]null[out]"; else
  prev="v0"; off=$(python3 -c "print($EACH-$FADE)")
  for ((i=1;i<n;i++)); do
    o=$(python3 -c "print(round(($EACH-$FADE)*$i,3))")
    fc+="[$prev][v$i]xfade=transition=fade:duration=$FADE:offset=$o[x$i];"; prev="x$i"
  done; fc+="[$prev]null[out]"; fi
ffmpeg -loglevel error -y "${inputs[@]}" -filter_complex "$fc" -map "[out]" -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -movflags +faststart -r "$FPS" "$out"
echo "wrote $out"
