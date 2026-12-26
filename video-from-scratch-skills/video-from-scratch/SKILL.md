---
name: video-from-scratch
description: Master workflow for making a finished video with no source footage. Use when asked to create, make or build a video, reel, ad, explainer or promo from nothing (only a brief, brand colours, photos or text). Chains brief, script, storyboard, voiceover, code-drawn visuals, sound design, render and QA, and tells you which companion skill to open at each step.
---

# Video from scratch

You can make a real, publishable video with only code, ffmpeg and (optionally) a few supplied photos. This skill is the checklist; the companion skills hold the details.

## Companion skills (open the one you need at that step)
| Step | Skill |
|---|---|
| 2-3 script + storyboard | `video-scriptwriting-storyboard` |
| 4 voice + word timings | `captions-and-voiceover` |
| 5 visuals | `html-video-engine` (core), `motion-and-kinetic-type`, `animated-stats-and-charts`, `photo-to-video` |
| 6 sound | `audio-sfx-music-mix` |
| 7-8 render + check | `html-video-engine` (render.js), `video-qa` |
| music supplied by the user | `soundtrack-first-edit` (do this BEFORE storyboarding) |
| hero vehicle/product with no photos | `webgl-3d-showroom` |
| automotive / local service ads | `local-business-ad-videos` |
| generated (AI) shots, only if approved | `ai-footage-shots` |

## Workflow (do not skip steps; each one prevents a re-render)
1. **Brief (5 lines, ask only what you cannot infer).** Goal (one action: call, book, follow), audience, platform + aspect (9:16 Reels/TikTok/Shorts 1080x1920, 1:1 1080x1080, 16:9 1920x1080), length, brand (hex colours, font, logo file), and the *facts you are allowed to use*. Never invent business facts, prices, reviews, stats or before/after claims. Use clearly marked placeholders (e.g. `[CLIENT STAT]`) and list them for the user.
2. **Pick the length by job.** Hook-driven ad 12-20 s; Reel/Short 20-35 s; explainer 45-90 s. Shorter wins unless the story needs more.
3. **Script**, then **storyboard table** (scene, seconds, on-screen text, visual, sound). See the scriptwriting skill. Get the VO read time right: about 2.5 words/second for energetic ad reads, 2.2 for explainers.
4. **Voice.** Real human or approved TTS if available; otherwise build timing with an estimate and say plainly that the voice is a placeholder. Generate `words.json` (real timings from audio, or estimated).
5. **Build the visuals** as one HTML timeline using `html-video-engine/scripts/engine.js`. Every animation is a function of time, so the render is deterministic. Start from `html-video-engine/templates/vertical-ad.html`. Keep text inside the safe zone.
6. **Sound.** Synthesize or supply SFX and a music bed; duck music under voice; normalise to -14 LUFS (social). Silent video is a finished-state failure for social.
7. **Preview cheap, render once.** Render a 3-5 s range with `--from/--to` at `--crf 28` to check layout, then full render at `--crf 18`.
8. **QA** with `video-qa/scripts/qa.sh`, then actually look at the contact sheet and the first and last frames. Fix, re-render.
9. **Deliver** the MP4, the project folder (HTML + assets + words.json), the script, and a short list of placeholders/assumptions. Do not post or upload anywhere without the user saying so.

## Rules that decide quality
- **Hook in the first 1.5 s**: a claim, a question, a number or a visual change. No logo intros, no "Hi, I'm...".
- One idea per scene, 2-4 s per scene for 9:16. A visible change (cut, move, text change) at least every ~2 s.
- Text: max ~7 words on screen at once, 100 px+ headline on 1080 wide, high contrast (4.5:1 minimum), one accent colour.
- Motion: ease-out for entrances, ease-in for exits, 0.3-0.6 s for entrances; never linear except progress bars. Animate with intent: stagger words 0.06-0.12 s apart.
- Safe zone for 9:16: keep text between 13% and 75% of the height and out of the right 14% (platform UI covers the rest).
- One CTA, last 2-3 s, spoken and written. Hold the final card at least 1.5 s.
- Audio is half the video: SFX on every major text/scene change (quiet), music at about -22 dB under voice.
- Brand: use only supplied logo/colours/fonts. If a font is missing, check `fc-list` and fall back to Inter or DejaVu Sans; do not embed unlicensed fonts.

## Failure checklist
Blank frames (scene `display:none` and no tween) / text overlapping / audio longer than video / clipped text on long words / missing placeholders list / loudness off / a number or claim not supplied by the client. Fix before delivering.

## Quality bar (learned the hard way)
A first example with only text on a dark background was rejected as "shockingly bad". Every video needs: (1) one hero visual that fills the middle of the frame (drawn illustration, client photo or real footage), (2) a visible transformation or reveal, not just words appearing, (3) the whole frame used (no dead bottom third), (4) headlines sized to fit: longest word width = chars x 0.68 x font-size for uppercase 900 weight, must be <= 940 px, (5) timed SFX on every beat, (6) no debug or placeholder sentences shown on screen. Study `html-video-engine/templates/photo-ad.html` (photographic; a code-drawn car was judged cartoonish, so use real or stock photos for any vehicle) and check frames from the contact sheet before delivering.
