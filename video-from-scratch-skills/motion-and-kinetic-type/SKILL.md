---
name: motion-and-kinetic-type
description: Motion design rules for code-drawn video, especially kinetic typography. Use when animating text, titles, lower thirds, logos, shapes, or transitions in an engine.js timeline: easing choices, timing numbers, stagger, hierarchy, type sizes, transitions, and what to avoid. Pair with html-video-engine.
---

# Motion and kinetic type

## Timing numbers (30 fps)
- Text entrance 0.35-0.6 s; stagger words 0.06-0.12 s (fast 0.04 for long lines).
- Hold readable text: words/3 seconds + 0.5 s (6 words = 2.5 s).
- Exit 0.15-0.25 s (faster than entrance). Overlap next scene's entrance by 0.1-0.2 s.
- Hero move per scene: one. Everything else stays still or drifts under 25 px/s.
- Beat-sync: pick a BPM; place cuts on beats (`beat = 60/bpm`), hits on bar starts (`4*beat`).

## Easing
Entrance `expoOut` / `easeOut` (fast start, soft land). Pop-in `backOut` (about 10% overshoot). Exit `easeIn`. Springy emphasis `spring`. Linear only for progress bars and constant drifts. Never `easeInOut` on text that should feel snappy.

## Type
- Hierarchy: kicker (36-44 px caps, tracking .14em, accent) / headline (110-140 px, weight 800, line-height 1.0-1.05) / support (48-56 px, weight 500, muted).
- One accent colour. Emphasise 1 word per line. Max 7 words on screen.
- Tight negative tracking on big type (-0.02em); positive tracking on small caps.
- Contrast: 4.5:1 minimum; on busy backgrounds add a 0.5 scrim or shadow.
- Do not animate letter-by-letter on long lines; it is unreadable. Word-level for lines, letter-level only for 1-2 word hero titles.

## Patterns that work
1. **Word stagger rise** (y 70 -> 0, opacity 0 -> 1): default headline.
2. **Mask wipe**: text slides up from inside an overflow-hidden line.
3. **Scale punch**: key word scales 1.0 -> 1.12 -> 1.0 over 0.25 s on its spoken beat.
4. **Number slam**: counter then 4-6 px shake on land + hit SFX.
5. **Underline draw**: SVG line `stroke-dashoffset` from length to 0 over 0.4 s under the key word.
6. **Highlighter swipe**: accent rectangle `scaleX` 0 -> 1 behind a word (transform-origin left).
7. **Split screen reveal**: two panels slide apart to uncover the next scene.

## Transitions
Cut on action is the default. Whip pan (x 80 px + blur 12 px, 0.15 s) with a whoosh; fade only for emotional/slow pieces; avoid spins, cube flips and star wipes.

## Avoid
Everything moving at once; bouncing text with no sound; centred paragraph text; more than two typefaces; animation longer than the line is spoken; motion that continues after the point has landed.
