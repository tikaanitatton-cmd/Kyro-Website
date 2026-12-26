---
name: html-video-engine
description: Draw and render videos with code. A tiny deterministic HTML timeline engine (engine.js) plus a frame-by-frame renderer (render.js, Playwright + ffmpeg) that outputs an MP4 with no source footage. Use when you must create animated text, shapes, counters, scenes, lower thirds, ads or explainers programmatically, or when other video skills say to build the visuals.
---

# HTML video engine

Everything visual is a pure function of time `t`. The renderer sets `t` itself, screenshots each frame and pipes it to ffmpeg, so output is identical on every run and never drops frames. **Do not use CSS animations, `setTimeout` or `requestAnimationFrame`** in scene files: they run on wall-clock time and will not be captured correctly.

## Files
- `scripts/engine.js`: `Timeline({duration})` with `show`, `to`, `stagger`, `counter`, `on`, `ready`.
- `scripts/captions.js`: word-by-word caption helper (feeds on `words.json`).
- `scripts/render.js`: renders `scene.html` to MP4.
- `templates/photo-ad.html`: the quality bar (real photos, beat-synced cuts, push transitions). `templates/detailing-ad.html`: 15 s 9:16 ad with a drawn car, swirl-to-gloss light sweep, water beads, slam-in headlines, service chips and CTA (the quality bar: study it). `templates/vertical-ad.html` is only a minimal 3-scene skeleton.
- `references/recipes.md`: patterns (wipe, shake, parallax, logo reveal, split text, progress bar, glitch).

## Quick start
```bash
cp templates/vertical-ad.html myvideo/scene.html     # keep ../scripts paths valid or fix the <script src>
NODE_PATH=$(npm root -g) node scripts/render.js myvideo/scene.html out.mp4 --fps 30 --width 1080 --height 1920 [--audio mix.wav]
# preview range, small and fast:
NODE_PATH=$(npm root -g) node scripts/render.js scene.html prev.mp4 --from 3 --to 7 --crf 28
```
Requires Node, Playwright with Chromium (`npm i -g playwright` if absent; do not reinstall browsers if `chromium.launch()` already works) and ffmpeg. Measured: 12 s at 1080x1920/30 fps renders in about 20 s on a small container.

## Authoring rules
1. Declare scenes as full-frame `position:absolute; inset:0; display:none` sections and reveal each with `T.show('#s1', start, end)` (4th arg `'flex'` if the scene uses flex layout).
2. Animate with `T.to(sel, {opacity:1,y:0}, start, duration, {from:{opacity:0,y:40}, ease:'expoOut'})`. Always give `from` for entrances, because the element must be in its hidden state before `start`.
3. For several tweens on one element, order them by start time; the engine replays them in order. Exits: tween back to opacity 0 with `from` equal to the visible state.
4. Eases: `linear easeIn easeOut easeInOut expoOut backOut spring snap`. Entrances `expoOut`/`easeOut`; pop-ins `backOut`; exits `easeIn`.
5. Per-frame custom drawing (canvas, SVG paths, particles): `T.on(t => draw(t))`. Never keep state between calls; compute everything from `t` (use seeded random, e.g. mulberry32).
6. Animatable props: `opacity x y scale scaleX scaleY rotate blur` and any `--css-var`. Colour fades: stack two elements and crossfade.
7. Layout in absolute pixels at the final resolution. Fonts: use installed ones (`fc-list`), e.g. Inter, DejaVu Sans; for custom fonts use `@font-face` with a local file and the renderer waits for `document.fonts.ready`.
8. Call `T.ready()` last. If `page.waitForFunction` times out, a script error occurred: render.js prints `PAGE ERROR`.
9. Performance: avoid `filter: blur()` on large moving layers; cap particles under ~2000 DOM nodes (use canvas beyond that).
10. Check frames yourself: `ffmpeg -ss 5 -i out.mp4 -frames:v 1 f.png` and view it. Look for blank scenes (all elements `display:none` or opacity 0 at that time).

## Known pitfalls (hit and fixed during testing)
- `show()` must set `display:block` explicitly: clearing the inline style falls back to the stylesheet's `display:none` and the scene vanishes. The shipped engine does this.
- Text with `display:inline-block` words needs `margin-right`, not spaces, to space correctly when each word is tweened.
- GPU-less containers: JPEG frames (default, quality 95) are faster than PNG; pass `--png` only for flat-colour graphics where banding matters.
