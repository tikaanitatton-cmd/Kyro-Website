#!/usr/bin/env bash
# Render 6 key frames (before, drop, close-up wheel, top-down, side pass, end) into one contact sheet so you can tune the look fast.
#   bash tune.sh [--light 0.25] [--world 0.10] [--car-color 050f2c] [--samples 96] ...   (any build_ad.py option)
# Needs `blender` on PATH (or BLENDER=/path/to/blender) and ffmpeg. Output: render/tune/sheet.png
set -e
BL=${BLENDER:-blender}; OUT=render/tune; rm -rf $OUT; mkdir -p $OUT
for f in 20 100 140 190 240 440; do
  $BL -b -P build_ad.py -- --out $OUT/f$f --frames $f-$f --scale 50 --samples 96 --render "$@" >/dev/null 2>&1
  cp $OUT/f$f/beauty/$(printf %04d $f).png $OUT/$f.png
done
ffmpeg -y -loglevel error $(for f in 20 100 140 190 240 440; do echo -i $OUT/$f.png; done) -filter_complex "hstack=6,scale=2400:-1" $OUT/sheet.png
echo "open $OUT/sheet.png"
