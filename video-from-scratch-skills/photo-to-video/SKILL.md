---
name: photo-to-video
description: Turn client photos (cars, jobs, products, team, premises) into a polished video with motion, captions and sound. Use when the only assets are still images. Provides a verified ffmpeg Ken Burns + crossfade script and guidance for combining photos with the HTML engine, including honest before/after handling.
---

# Photo to video

## Quick slideshow (verified)
```bash
bash scripts/kenburns.sh out.mp4 --w 1080 --h 1920 --each 3.2 --fade 0.5 a.jpg b.jpg c.jpg
```
Alternates push-in, push-out and pan so no frame is static; crop-to-fill (no stretching). Total length = `each*n - fade*(n-1)`. Use photos at least as large as the output, ideally 2x. The script pre-scales 2x to avoid zoom jitter. Add `audio` afterwards with the mix skill.

## Better: photos inside the HTML engine
Use `<img>` or CSS `background-image` full-frame scenes and animate `scale` 1.0 -> 1.08 with `easeOut`, then lay kinetic text, counters, captions and a CTA over them (see `html-video-engine`). Add a dark gradient scrim behind text (opacity 0.45-0.6).

## Photo selection and prep
- 6-10 photos for 20-30 s; hero shot first (hook), details second, result last.
- Vertical or square originals work best for 9:16; crop landscapes to the subject, not the centre. Keep the subject inside the safe zone.
- Consistent grade: if photos vary, apply one `eq`/curves tweak to all (`-vf eq=contrast=1.05:saturation=1.1`); do not over-process cars: paint colour must stay true.
- Remove nothing and add nothing: no fake reflections, no digitally "improved" results. Use only photos the client owns or has cleared; check for visible plates, faces and customer property and ask before using them.

## Before/after
Use real, same-angle, same-light pairs. Hard cut or a wipe at 50%; hold each state 1.2 s; label BEFORE / AFTER. If the pair is not comparable, do not present it as one.

## Rhythm
2.0-3.2 s per photo at 9:16; cut on the voiceover phrase; vary scale of shot (wide, mid, detail). Last photo plus CTA card holds 2.5 s.
