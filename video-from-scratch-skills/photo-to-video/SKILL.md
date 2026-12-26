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

## Getting photos when the client has none: stock (verified method)
1. Prefer the client's own photos. Otherwise use free-licence stock, via the **official API**, not page scraping: Pexels, Unsplash and Pixabay pages return 403 or an anti-bot challenge to automated clients (do not try to get around that). A free Pexels API key takes about a minute to create; in a Claude Code cloud session save it with `request_credential` for host `api.pexels.com`, then call `curl -H "Authorization: proxy-injected" "https://api.pexels.com/v1/search?query=car%20detailing&orientation=portrait&size=large&per_page=8"`. Download `src.large2x`.
2. Pull 60-80 candidates across 8-10 varied queries (e.g. car detailing, car polishing, ceramic coating car, car wash foam, water beads car paint, car wheel close up, glossy car paint reflection), build numbered contact sheets with ffmpeg (fixed-size crops so `hstack` works), and choose by eye.
3. Choose for the story, not the subject: a hook image with visible texture/problem, a process shot, 2-3 glossy results, a detail triptych, one calm dark image for the CTA background. Prefer images without recognisable faces or dominant third-party badges; if a person or brand is visible, say so.
4. Record photographer, page URL and licence (`credits.json`). Pexels licence: free for commercial use, attribution optional, but no implying endorsement and no reselling unaltered. **Stock photos are not the client's work**: never present them as their jobs or results. Swap in real photos before publishing.
5. Template: `html-video-engine/templates/photo-ad.html` (15 s, 100 BPM, cuts on beats every 1.8 s, push-up transitions, slow push on every photo, flash + light sweep on each cut, grain and vignette, triptych, CTA). Replace the images and text, keep the structure.

Layout lessons from rendering it: uppercase 900-weight Inter is about 0.66 em per character, so `max font-size = 940 / (0.66 x longest line chars)`; put headlines in the lower third over a dark scrim for photos; kicker labels need 40 px+ with a shadow to read on photos.
