# Video-from-scratch skills

Make finished videos with no source footage: write, voice, draw, animate, score, render and QA with code and ffmpeg. Everything here was exercised end to end in a Linux container (Node + Playwright Chromium + ffmpeg + Python/numpy), except where a skill says "not verified".

| Skill | What it does |
|---|---|
| `video-from-scratch` | Master workflow, rules, failure checklist; routes to the others |
| `video-scriptwriting-storyboard` | Hooks, structures, timing maths, storyboard table |
| `html-video-engine` | Deterministic timeline engine + frame-exact renderer + 12 s 9:16 ad template |
| `motion-and-kinetic-type` | Timing, easing, type and transition rules |
| `animated-stats-and-charts` | Counters, bars, rings, before/after, timelines, honesty rules |
| `photo-to-video` | Ken Burns + crossfade script, photo handling |
| `captions-and-voiceover` | VO options, word timings, synced captions |
| `audio-sfx-music-mix` | Synthesised SFX + music bed, ducked mix, LUFS targets |
| `video-qa` | Automated probes, contact sheet, checklists, claims audit |
| `local-business-ad-videos` | Automotive/local-service ad angles and compliance |
| `webgl-3d-showroom` | three.js 3D cars/products rendered headless: studio-strip reflections, paint before/after, beat-locked cameras |
| `soundtrack-first-edit` | Build the video around a supplied track: beat/drop analysis, click-verified grid, beat-locked cut list, scroll-stopping checklist |
| `ai-footage-shots` | Gated, cost-capped use of generated shots |

Install: copy the skill folders into `~/.claude/skills/` (or your agent's skills folder). Scripts use relative paths; keep each skill's `scripts/` beside its `SKILL.md`. `html-video-engine/templates/*.html` loads `../scripts/engine.js`.

Requirements: Node 18+, `playwright` with Chromium, ffmpeg/ffprobe, Python 3 with numpy. Optional: faster-whisper (word timings), piper-tts (local voice).

`example/car-3d/` is the current quality bar: a real-time-lit 3D car (no photos, no stock) built around a user-supplied track, with beat-locked cuts and a before/after paint transformation on the drop. `example/photo-ad/` (stock photos) and `example/vector-car/` (code-drawn) are kept for comparison. Music is never committed; see `example/car-3d/build.sh`.
