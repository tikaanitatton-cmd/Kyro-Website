#!/usr/bin/env bash
# Rebuild the 3D ad around a track you supply. Needs: node + playwright (chromium), ffmpeg, python3+numpy.
# 1) put your track at music/trackB.mp3   2) (optional) re-analyse: python3 -I ../../soundtrack-first-edit/scripts/analyze_track.py music/trackB.mp3 an.json --window 15
# Timing constants in index.html (B, DROP, FIN, shot cut times) come from that analysis: this edit uses BPM 81.05, window start 15.501 s, drop at +2.961 s.
set -euo pipefail
cd "$(dirname "$0")"; ROOT=../..; S=$ROOT/audio-sfx-music-mix/scripts
mkdir -p work && python3 -I $S/synth.py kit work/sfx >/dev/null
ffmpeg -loglevel error -y -ss 15.501 -t 15.1 -i music/trackB.mp3 -af "afade=t=out:st=14.85:d=0.25" -ar 48000 -ac 2 work/music_cut.wav
python3 -I $S/mix.py work/final.wav --dur 15.1 --music work/music_cut.wav --music-db -6 --sfx work/cues.json --lufs -14
(cd $ROOT && python3 -m http.server 8777 >/dev/null 2>&1 & echo $! > /tmp/srv8777.pid); sleep 1
for c in "0 5.0 c1" "5.0 10.0 c2" "10.0 15.1 c3"; do set -- $c
  NODE_PATH=$(npm root -g) node $ROOT/html-video-engine/scripts/render.js http://localhost:8777/example/car-3d/index.html work/$3.mp4 --fps 30 --from $1 --to $2 --crf 16 & done; wait
kill $(cat /tmp/srv8777.pid) 2>/dev/null || true
printf "file c1.mp4\nfile c2.mp4\nfile c3.mp4\n" > work/list.txt
ffmpeg -loglevel error -y -f concat -safe 0 -i work/list.txt -c copy work/video.mp4
ffmpeg -loglevel error -y -i work/video.mp4 -i work/final.wav -map 0:v -map 1:a -af volume=-1.4dB -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a aac -b:a 224k -shortest -movflags +faststart out.mp4
bash $ROOT/video-qa/scripts/qa.sh out.mp4 qa
