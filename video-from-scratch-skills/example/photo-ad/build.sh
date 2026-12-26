#!/usr/bin/env bash
# Build the photo ad (about 1 min). Run from this folder. Photos are Pexels stock (see ../../../stock-photos/README.md).
set -euo pipefail
S=../../audio-sfx-music-mix/scripts; R=../../html-video-engine/scripts/render.js
python3 -I $S/synth.py kit sfx && python3 -I $S/synth.py bed bed.wav --dur 15 --bpm 100 --mood warm
python3 -I $S/mix.py mix.wav --dur 15 --music bed.wav --music-db -16 --sfx cues.json --lufs -14
NODE_PATH=$(npm root -g) node $R scene.html out.mp4 --fps 30 --audio mix.wav
bash ../../video-qa/scripts/qa.sh out.mp4 qa
rm -f bed.wav mix.wav; rm -rf sfx qa/strip.png
