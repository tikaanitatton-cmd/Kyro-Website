---
name: webgl-3d-showroom
description: Render photoreal-looking 3D product/vehicle shots with no photos or stock images, using three.js in headless Chromium (software WebGL) and the html-video-engine renderer. Use when a video needs a hero car/product that must look real, when stock and photos are not available, or for cinematic camera moves, moving studio reflections and before/after paint states. Includes the working car-detailing scene.
---

# WebGL 3D showroom (verified)

Working project: `example/car-3d/` (index.html + vendored three.js + CC-BY car model). It renders a 15 s 9:16 ad in 3D, beat-locked to a supplied track.

## Why this beats code-drawn art
A glTF model with PBR materials (clearcoat, metal flakes, transmission glass) lit by an HDR-style studio environment looks like a real render. Hand-drawn SVG cars looked cartoonish and were rejected.

## Pipeline
1. Serve the project folder: `python3 -m http.server 8777` (ES modules and glTF need http, not file://).
2. Page loads three.js from `vendor/`, the model from `assets/`, builds the scene, and registers `T.on(update)` with the engine so every frame is a pure function of time `t` (camera, materials, lights, overlays). Call `T.ready()` after `await`ing the model.
3. Render: `node html-video-engine/scripts/render.js http://localhost:8777/example/car-3d/index.html chunk.mp4 --from A --to B`. Launch flags for software WebGL are built in (`--use-angle=swiftshader`). Measured 1.4-3.6 s per 1080x1920 frame; 450 frames takes about 25 min on one process, so **render 3 chunks in parallel** then `ffmpeg -f concat -safe 0 -i list.txt -c copy video.mp4` and mux the audio.
4. Preview stills first (`__seek(t)` + screenshot, about 2 s each): check 8-12 timestamps on a contact sheet before the long render.

## Look recipe (what made it work)
- Environment: a dark room made of emissive plane strips (overhead long strips, tall side strips, one warm and one cool accent bar), baked with `PMREMGenerator.fromScene`, then `scene.environmentRotation.y` animated per shot so reflections sweep across the paint. That sweep is the "gloss" look.
- Tone mapping ACES, exposure about 1.0; rim lights (warm orange behind-left, cool cyan behind-right); a mirrored clone of the car under a 80% black floor plane for a showroom reflection; a radial contact-shadow blob.
- Paint before/after: before = high clearcoat roughness (0.55), lower clearcoat, a generated **swirl-scratch clearcoat normal map**, greyer colour, dim environment (0.55). After = clearcoat roughness 0.02, no clearcoat normal, deep colour, environment 1.25. Switch exactly on the music drop with a white flash and shake.
- Camera: per-shot position/target/fov lerps with easing; cut on beats; fov "beat pulse" (about 3.5% on every beat after the drop); small roll (dutch) on macro shots.
- Overlays (HTML over the canvas): kinetic type rising from masks, flashes on cuts, grain, vignette, progress bar.

## Pitfalls found
- Water-bead normal maps on a clearcoat read as black gravel at any scale; do not use them without real refraction. Use gloss sweeps instead.
- Glass with transmission blows out under bright strips: set `envMap=scene.environment` and `envMapIntensity=0.22` on glass materials.
- Models can carry third-party text/logos (this one has a Khronos mark on the tyre sidewalls): remove the map or hide the mesh before using in a client ad.
- Check part positions with Box3 on named meshes before framing macros (front is +z in this model).
- Clip text to the frame: uppercase 900-weight Inter is about 0.66 em per character.

## Licences
three.js MIT. Car: Khronos "Car Concept" (CC BY 4.0; source model CC0 by Unity Fan): keep `ATTRIBUTION.md` and give credit when asked. Music is the user's and is never committed.

## Type behind the subject (depth-layered text)
Put giant words *inside* the 3D scene as a camera-facing plane (CanvasTexture, `toneMapped:false`, `fog:false`, `depthWrite:false`, `renderOrder:-1`) placed `behind` metres past the camera target along the view ray, scaled to fill the frame width at that depth. The car then occludes the letters naturally. Frame the car in the lower half (aim the target above it) and set the plane's screen offset so the car's top edge overlaps the bottom of the words. Use this for hero/wide shots; keep normal front captions on macro shots. See `example/car-3d/index.html` (`TXT`, `texts`, shot fields 11-13).

## Realism upgrades (v3, verified)
- Light with a **real HDRI** (Poly Haven CC0, `RGBELoader` + `PMREMGenerator.fromEquirectangular`), not hand-built strips: the paint then reflects real softboxes. Keep the scene background dark so it still looks like a studio.
- Real shadows (`DirectionalLight` PCFSoft 2048) + a rough dark `MeshStandardMaterial` floor (noise roughnessMap, low envMapIntensity) + mirrored clone.
- `EffectComposer` (HalfFloat target, samples 4) -> RenderPass -> **sanitise pass** -> UnrealBloom (threshold 1.4, strength .22) -> OutputPass. **Always add the sanitise pass** (`isnan/isinf -> 0`, clamp 5): without it bloom spread NaN pixels into large black rectangles. Call `gl.finish()` after render.
- Soften flake normal (`normalScale` .35) or macros look like glitter. Avoid interior shots on stylised models: they read as game assets.
- Limit: a CC-BY concept model still reads as CGI. For true photographic realism use the client's real footage.

## Camera realism (v4)
Depth of field (`BokehPass`, focus = camera-to-target distance, wider aperture on macros), handheld shake (summed sines, deterministic), radial chromatic aberration pass before `OutputPass`, subtle orange-peel clearcoat normal (scale about .12; stronger looks like gravel), dark blurred HDRI as background (intensity about .01-.02; brighter washes out contrast). DOF roughly adds 50% render time.

## Model quality (v5, biggest realism jump)
Model choice matters more than any effect. The stylised CarConcept read as CGI; the Draco-compressed three.js `ferrari.glb` (CC BY, plain flat-colour materials, no textures) reads as a real car once you assign your own PBR materials by material name (physical clearcoat paint, rim metal, rubber, tinted glass, emissive LEDs, procedural carbon twill). Load with `DRACOLoader` (copy `examples/jsm/libs/draco/gltf`). Rotate the model so its front is +z. Strip manufacturer badges by deleting small triangle islands in world-space boxes (find them with a connected-components probe) and hide centre-cap/steering-emblem meshes. Keep DOF aperture low on macros (about .0005) or close-ups smear. Debug cameras: `?cam=x,y,z,tx,ty,tz,fov`, `?hide=meshName`.

## Put the subject in a real place (v6)
A black void is the strongest "rendered" tell. Use a photographed HDRI of a real location (Poly Haven `autoshop_01` for car work) as both lighting and **visible background** with `GroundedSkybox(hdr, height≈2.2, radius 60)` so the floor is the real floor and the car's shadow/reflection land on it (keep a very low-opacity black reflective plane + mirrored clone). Darken the skybox (colour scalar .3-.45) and add a soft canvas `shadowBlur` plus a top scrim so the in-scene type stays readable over a busy real background.

## Imperfection + grade (v7)
Add what real footage has: roughnessMap with blotchy gloss variation, a dust/streak albedo `map` on the "before" paint state only (toggle `map` when the state changes, `needsUpdate=true`), darker rougher rims, then a camera-ish grade on the canvas via CSS (`saturate(.88) contrast(1.06) blur(.5px)`) plus a lifted-blacks overlay (`mix-blend-mode:lighten`). Still CGI up close; real footage remains the only fully real option.
