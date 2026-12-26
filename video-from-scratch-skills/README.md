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
| `ai-footage-shots` | Gated, cost-capped use of generated shots |

Install: copy the skill folders into `~/.claude/skills/` (or your agent's skills folder). Scripts use relative paths; keep each skill's `scripts/` beside its `SKILL.md`. `html-video-engine/templates/*.html` loads `../scripts/engine.js`.

Requirements: Node 18+, `playwright` with Chromium, ffmpeg/ffprobe, Python 3 with numpy. Optional: faster-whisper (word timings), piper-tts (local voice).

See `example/` for a finished 15 s ad (script, scene, cues, rendered `out.mp4`). Rebuild with `bash example/build.sh`. Quality bar: a full-frame layout, one hero visual (here a drawn car), a visible transformation, headlines sized so the longest word fits (about 0.68 em per uppercase character), timed SFX, and no placeholder wording shown on screen except the brand/phone/suburb slots.
