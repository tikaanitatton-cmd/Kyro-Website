# Tool Adapters & Programmatic Verification (`editorial-cut-craft`)

Practical implementation translations for the rules that behave differently—or silently break—across **NLEs (Premiere / DaVinci / AE)**, **HyperFrames**, **Remotion**, and **FFmpeg / `video-use`**.

---

## 1. Overlapping Reverb-Tail Bus (`R15`)

**Core trap:** Any pipeline that binds audio lifetime to a scene/segment container clips the reverb tail at the cut (`Harsh Cutoff`).

| Environment | How to Implement Cleanly | What Breaks |
|---|---|---|
| **Premiere / DaVinci / AE** | Split only the last `0.5–1.0s` of the music cue onto a dedicated **track-level reverb bus** (e.g., Premiere *Studio Reverb*, Room Size/Decay in upper third; Fairlight Aux Send). Leave main cue track dry. | Putting reverb as a *clip effect* (truncates at clip out-point). |
| **HyperFrames** | Contract #1 clips elements at `[start, start+duration)`. Render the wet tail as a separate pre-baked `<audio>` asset whose `data-duration` extends `1.5–3.0s` past the visual cut on an independent audio track. | Nesting `<audio>` inside a scene container that ends at the cut. |
| **Remotion** | Place the split wet-tail `<Audio>` inside a sibling overlapping `<Sequence from={cutFrame - tailLead} durationInFrames={tailLead + tailDecay}>` spanning across the scene boundary. | Placing `<Audio>` inside the outgoing scene's `<Sequence>` (unmounts on cut). |
| **FFmpeg / `video-use`** | Extract the ending snippet, pad silence (`apad=pad_dur=2.5`), apply reverb (`aecho` / convolution `afir`), and mix (`amix`) onto the continuous master audio stream across the cut. | Applying reverb inside per-segment files before `-c copy` concat (hard-chops tail). |

```bash
# FFmpeg overlapping tail recipe (razor-split last 0.8s at t=17.4s, pad 2.5s, wet tail, crossfade onto master)
ffmpeg -i music.wav -filter_complex \
  "[0:a]atrim=0:17.42,afade=t=out:st=17.40:d=0.02[dry]; \
   [0:a]atrim=17.4:18.2,asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.02,afade=t=out:st=0.78:d=0.02,apad=pad_dur=2.5,aecho=0.8:0.88:60|120:0.4|0.25,adelay=17400:all=1[tail]; \
   [dry][tail]amix=inputs=2:normalize=0[out]" -map "[out]" music_with_tail.wav
```

---

## 2. Subtractive Grading Without Breaking Contracts (`R11`)

| Environment | Safe Implementation | Contract / Visual Trap |
|---|---|---|
| **DaVinci / Premiere** | DaVinci `Color Boost = -2` (or Premiere Lumetri Vibrance `-5..-12`) — vibrance protects skin tones/midtones while calming loud backgrounds. | Slamming linear saturation washes out faces. |
| **HyperFrames** | **Contract #11:** Route *all* footage grades, saturation pulls, grain, blur, and vignettes through `npx hyperframes media-treatment` (`/media-use`). | **NEVER apply CSS `filter: saturate(...)` to `<video>`/`<img>` footage.** |
| **Remotion** | Pre-grade footage with FFmpeg `eq` for consistent color pipelines, or apply subtle CSS `saturate(0.88–0.95)` *only* to non-HyperFrames DOM/styled elements (avoid muting faces). | Over-saturating UI backgrounds so accents lose hierarchy. |
| **FFmpeg / `video-use`** | `-vf "eq=saturation=0.90"` (or `hue=s=0.90`) applied before burning/compositing crisp overlay graphics. | Grading *after* overlay composite dulls brand UI/accent typography. |

---

## 3. Anti-Click Micro-Fades on Dry Cuts & Vacuum Silence (`R03`, `R13`)

A "dry cut" (`R03`) or `0.4–0.6s` pre-drop digital silence vacuum (`R13`) means **no reverb tail or lingering score**—not a raw `0ms` waveform tear that clicks/pops.

| Environment | Implementation (`10–30ms` anti-click ramp) |
|---|---|
| **NLEs** | `15–25ms` Constant Power / Exponential crossfade or micro-fade-out at clip boundary. |
| **HyperFrames** | Automate `<audio>` gain `1 → 0` over `20ms` (`~1f @ 30fps`) at cut-out, and `0 → 1` over `20ms` at drop-in. |
| **Remotion** | Use `<Audio volume={(f) => interpolate(f, [end-1, end], [1, 0], {extrapolateLeft:'clamp', extrapolateRight:'clamp'})} />`. |
| **FFmpeg / `video-use`** | Matches `video-use` Hard Rule #3: `afade=t=out:st=<cut-0.02>:d=0.02` and `afade=t=in:st=<drop>:d=0.02`; for a `0.5s` vacuum silence window (`40.0–40.5s`), use `volume=enable='between(t,40.02,40.50)':volume=0` bracketed by `20ms` fades. |

---

## 4. Two-Half Speed-Ramp Curves (`R08`)

**Math note:** Verified AE Flow preset `cubic-bezier(0.63, 0.03, 1.00, 0.2)` starts nearly flat (`slope ≈ 0.048`) and finishes vertical (`slope → ∞`). It is **only the exit half** (slow plateau → fast cut-out). Pair it with a mirrored steep-in entry curve for a full steep-flat-steep ramp:
- **Entry half (fast catch → readable slow plateau):** `cubic-bezier(0.0, 0.8, 0.37, 0.97)`
- **Exit half (slow plateau → fast ramp into cut):** `cubic-bezier(0.63, 0.03, 1.00, 0.2)`

| Environment | Implementation | Live-Action vs. Vector/HTML |
|---|---|---|
| **After Effects / NLE** | Enable Time Remapping; shape Value Graph into steep-in → flat plateau → steep-out (Flow exit preset `0.63, 0.03, 1.00, 0.2`); enable frame/pixel motion blur across cut. | Pre-interpolate live-action video to `119.88 fps` (e.g., RIFE 4.0) before slow plateaus; vector/text layers need no RIFE at `30 fps`. |
| **HyperFrames / GSAP** | Chain two GSAP/CSS-keyframe segments on transform/progress (ease-out entry → linear/slow reading plateau → ease-in exit); avoid animating `<video>` playbackRate abruptly. | Native DOM/SVG/3D keyframes stay smooth at `30 fps` without RIFE. |
| **Remotion** | Compose `Easing.bezier(0.0, 0.8, 0.37, 0.97)` for segment 1 and `Easing.bezier(0.63, 0.03, 1.00, 0.2)` for segment 2 via `interpolate()`; use `playbackRate` only on pre-interpolated high-FPS video. | Decelerate smoothly during copy holds (`R08`) while keeping `30 fps` text crisp. |
| **FFmpeg** | Pre-render smooth slow-mo (`minterpolate` or external RIFE) before `setpts` speed segments; avoid raw `setpts` slowdown on `24–30 fps` live footage (visible stutter). | Best reserved for pre-baked shots rather than complex multi-curve ramps. |

---

## 5. 3-Frame Off-White Flash & Brand Micro-Stings (`R09`)

**Keyframing trap:** `f-1: 0% → f0: 85% → f+1: 0%` renders only **1 visible frame** (`f0`). Use a **3-visible-frame / `~100ms`** envelope (`#F5F2EB`, never `#FFFFFF`):

| Frame Rate | Envelope Keyframes (`#F5F2EB` solid overlay) | Alternative: Brand Logo Micro-Sting (`200–270ms`) |
|---|---|---|
| **`24–30 fps`** | `f-2: 0` → `f-1: 0.30` → **`f0 (cut): 0.85`** → `f+1: 0.30` → `f+2: 0` *(3 visible frames, `~100–125ms`)* | `6–8 frames` solid brand accent bg + centered crisp white vector mark (`opacity: 1`, hard cut in/out) |
| **`60 fps`** | `f-3: 0.25` → `f-2: 0.55` → `f-1: 0.80` → **`f0 (cut): 0.85`** → `f+1: 0.55` → `f+2: 0.25` *(6 visible frames, `100ms`; `0` outside)* | `12–16 frames` solid brand accent bg + crisp white logo mark |

---

## 6. Composite Layer Stack & Optical UI Exception (`R21`, `R22`, Precedence #2)

Always stack **bottom-to-top** across NLE tracks, DOM `z-index`, Remotion `<AbsoluteFill>`, and FFmpeg `overlay` chains:
1. **Layer 1 (Bottom):** Clean live/archival/AI/3D plate (zero baked-in text, logos, or counters).
2. **Layer 2 (Surface Glue):** Film grain, chromatic aberration, FPS match, film burns, light leaks (*HyperFrames:* baked via `media-treatment`, not CSS filters).
3. **Layer 3 (In-World Optical UI — optional exception):** Product UI screens angled in 3D/macro space with shallow tilt-shift DOF, soft glass sheen, and subtle LCD RGB subpixel grid—**only when the active cursor/control/prompt stays razor-sharp in the focal plane**.
4. **Layer 4 (Top — Strictly Crisp):** Standalone marketing headlines, live numeric counters, tickers, logos, and safe-zone captions (never blurred, burned, or aberrated).

---

## 7. VO Ducking & J/L-Cuts (`R17`, `R18`)

- **J-cut (`0.5–1.5s` lead):** Start incoming VO/dialogue track `500–1500ms` *before* the visual cut to the speaker/demo; **L-cut:** let outgoing VO trail `500–1500ms` over incoming B-roll.
- **Routine VO Ducking (`-5` to `-8 dB`):**
  - *NLEs:* Keyframe music bus `-6 dB` with `150–250ms` attack/release around every VO phrase (or ducking sidechain).
  - *FFmpeg:* `sidechaincompress` (music sidechained to VO, `ratio=4:threshold=0.05:attack=150:release=300`) or explicit `volume` envelope (`-6dB` during VO timestamps).
  - *Remotion / HyperFrames:* Interpolate music track gain (`1.0 → 0.45`, approx `-7 dB`) over `200ms` into VO windows and back up on VO retirement (`R20`).

---

## 8. Programmatic AI Verification Commands (Pass 4 Proxies)

Run these when inspecting an exported render (`render.mp4`) without human ear/eye playback:

```bash
# 1. Muted 380px feed contact sheet (0.0s, 0.5s, 1.0s, 1.5s, 2.0s tiled 5x1) — R05, R19
ffmpeg -y -i render.mp4 -vf "fps=2,select='lte(t,2.1)',scale=380:-1,tile=5x1" -frames:v 1 /tmp/muted_2s_feed.png

# 2. Loudness, VO ducking & silence-drop / vacuum audit — R13, R15, R18
ffmpeg -i render.mp4 -af "silencedetect=n=-45dB:d=0.25,ebur128=framelog=info" -f null - 2>&1 | grep -E "silence_|M:" | head -n 60

# 3. Solo-SFX stem render (verify structure without music/VO) & peak-to-beat ms check — R02, R12
# Export SFX stem alone, then dump per-frame RMS peaks (dB) to compare against cut/beat timestamps (n=1600 = 33ms @ 48kHz / 1f @ 30fps):
ffmpeg -i sfx_only.wav -af "asetnsamples=n=1600,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=/tmp/sfx_rms.txt" -f null -

# 4. Color hierarchy & accent dominance thumbnail (64px blur proxy) + layer check at key beat — R11, R21, R22
ffmpeg -y -ss 00:00:12.0 -i render.mp4 -vf "scale=64:-1,scale=320:-1:flags=neighbor" -frames:v 1 /tmp/accent_check.png
ffmpeg -y -ss 00:00:12.0 -i render.mp4 -frames:v 1 /tmp/layer_fullres.png
```
