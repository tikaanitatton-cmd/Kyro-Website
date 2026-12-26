#!/usr/bin/env bash
# Automated QA for a rendered video. Usage: qa.sh video.mp4 [outdir]
# Writes: contact sheet (1 frame / second), first/last frame, loudness report, black/freeze/silence detection, spec summary.
# Then LOOK at contact.png and frame_*.png yourself: automated checks cannot judge taste, text overlap or safe zones.
set -uo pipefail
v=${1:?video}; o=${2:-qa_$(basename "${v%.*}")}; mkdir -p "$o"
echo "== spec"; ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,profile,width,height,r_frame_rate,pix_fmt,bit_rate -of default=nw=1 "$v"
ffprobe -v error -show_entries format=duration,size -of default=nw=1 "$v"
has_a=$(ffprobe -v error -select_streams a -show_entries stream=codec_name -of csv=p=0 "$v")
echo "audio: ${has_a:-NONE}"
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$v")
echo "== contact sheet"; n=$(python3 -c "import math;print(max(1,math.ceil($dur)))")
ffmpeg -loglevel error -y -i "$v" -vf "fps=1,scale=270:-1,tile=${n}x1:padding=4:color=black" -frames:v 1 "$o/strip.png"
cols=6; ffmpeg -loglevel error -y -i "$v" -vf "fps=1,scale=270:-1,tile=${cols}x$(( (n+cols-1)/cols )):padding=4:color=black" -frames:v 1 "$o/contact.png"
ffmpeg -loglevel error -y -ss 0.05 -i "$v" -frames:v 1 "$o/frame_first.png"
ffmpeg -loglevel error -y -sseof -0.2 -i "$v" -frames:v 1 "$o/frame_last.png"
echo "== black frames (>0.1s)"; ffmpeg -hide_banner -i "$v" -vf blackdetect=d=0.1:pix_th=0.05 -an -f null - 2>&1 | grep -o "black_start.*" || echo none
echo "== frozen video (>1.5s of no change)"; ffmpeg -hide_banner -i "$v" -vf freezedetect=n=0.003:d=1.5 -an -f null - 2>&1 | grep -o "freeze_start.*\|freeze_duration.*" || echo none
if [ -n "$has_a" ]; then
  echo "== loudness (target -14 LUFS social / -16 long-form; true peak <= -1.0)"
  ffmpeg -hide_banner -i "$v" -af ebur128=peak=true -f null - 2>&1 | awk '/Summary/{f=1} f' | grep -E "I:|LRA:|Peak:"
  echo "== silence gaps (>0.6s)"; ffmpeg -hide_banner -i "$v" -af silencedetect=n=-45dB:d=0.6 -f null - 2>&1 | grep -o "silence_start.*\|silence_duration.*" || echo none
fi
echo "== outputs in $o/"; ls "$o"
