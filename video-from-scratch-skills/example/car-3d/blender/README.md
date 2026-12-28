# Blender (Cycles) version of the detailing ad

Path-traced version of the same 15.1 s ad: same 12 shots, same beat cuts, same dull-to-gloss paint change on the drop.
It uses real light transport (real reflections, soft shadows, true depth of field, motion blur), which the web preview can't do.

**Needs:** Blender 4.2+ (tested headless on 5.3.1), ffmpeg, Node + playwright (only for the HUD/captions overlay), a GPU for sensible render times.

## 1. Render the car (the slow step)
```bash
cd video-from-scratch-skills/example/car-3d/blender
blender -b -P build_ad.py -- --render --samples 256 --out ./render          # 453 frames -> render/beauty/0000.png ...
```
- Open it in the UI instead: Scripting tab, open `build_ad.py`, Run. It saves `render/ad.blend` so you can fly the camera, then re-render.
- Test a few frames first: `--frames 80-100 --scale 50 --samples 64`.
- `--scale 200` = 2160x3840. `--samples 512` for the cleanest. `--gpu OPTIX|CUDA|HIP|METAL|ONEAPI|none` (default auto).
- Measured here on 4 CPU cores: ~4m40s per 1080x1920 frame at 128 samples. On any recent GPU expect seconds per frame, roughly 15-60 min for the whole ad. Use a render farm if you have one.
- Paint colour: `--car-color 050f2c` (hex, the glossy "after" colour). Look: `--light 0.25` (softbox strength; raise for brighter reflections), `--world 0.10` (workshop light). Lower values = deeper paint.
- Your own car: `--car yourcar.glb` (or `.blend`) **and** `--no-clean` (the badge removal and material swap are written for the bundled model). Then set the paint material's driver values yourself, or reuse `build_paint()`.

## 2. Transparent HUD, captions, CTA, end card
```bash
cd ../../..        # video-from-scratch-skills
python3 -m http.server 8777 &
NODE_PATH=$(npm root -g) node html-video-engine/scripts/render.js "http://localhost:8777/example/car-3d/index.html?overlay=1" /tmp/x.mp4 --fps 30 --to 15.1 --seq example/car-3d/blender/render/overlay
```
Takes seconds (no 3D). Edit the brand, phone, suburb and caption text in `index.html` first.

## 3. Composite + your audio
```bash
cd example/car-3d/blender
bash compose.sh render/beauty render/overlay ../out_blender.mp4 /path/to/your_mix.wav
```
Grade (slight desaturation) and film grain are added here.

## Notes
- The big words ("SWIRL MARKS?", "PAINT CORRECTED." ...) are planes inside the 3D scene behind the car (`type/*.png`, made by `node gen_type.js`), so the car occludes them for real and they get depth of field.
- **Licence:** the car is the three.js example Ferrari 458 (CC BY 4.0, credit in `../ATTRIBUTION.md`). It is a recognisable real make. Swap it for a licensed or generic car before using the ad for a paying client.
- `assets/ferrari/car_plain.glb` is the same car with the Draco compression removed (pip/portable Blender builds can't decode Draco).
- Verified here: scene builds and renders in Blender 5.3.1 on CPU, paint switches on frame 89, matte output works, overlay + compose work. NOT verified: full 453-frame run, any GPU backend, Blender 4.x.
- `--matte` renders a white-car-on-black matte (for compositing your own type or effects in post).

## Tuning on your GPU (fast loop)
`bash tune.sh --light 0.25 --world 0.10 --car-color 050f2c` renders 6 key frames at half size into `render/tune/sheet.png` (about a minute on a GPU). Change one number, re-run, compare.
- Paint looks silver / flat: lower `--light` (0.15) or `--world` (0.05).
- Too dark / no highlights: raise `--light` (0.4).
- Different colour: `--car-color` hex.
- Grainy: raise `--samples`. Final render: `--samples 256`.
- Edit `build_ad.py` for the rest: tone mapping (`setup_render`), floor (`build_env`), paint (`build_paint`).
