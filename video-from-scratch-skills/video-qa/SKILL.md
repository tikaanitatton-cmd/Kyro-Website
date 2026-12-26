---
name: video-qa
description: Quality-check a rendered video before delivering it. Runs automated probes (spec, black frames, freezes, loudness, silence), builds a contact sheet and first/last frames for visual review, and gives a pass/fail checklist for text, safe zones, brand, claims and platform specs. Use after every render of a from-scratch video.
---

# Video QA

## Run
```bash
bash scripts/qa.sh out.mp4 qa_out      # verified
```
Outputs `contact.png` (1 frame per second), `strip.png`, `frame_first.png`, `frame_last.png`, plus console probes. **Open the images and look.** Automated probes cannot see overlapping text, awkward crops or a wrong claim.

## Reading the probes
- **freeze_start/duration**: static holds are normal for CTA cards (<= 2.5 s) and stat holds; flag any freeze mid-scene that is not a deliberate hold. A 9 s freeze means the animation is not running.
- **black_start**: any black frame that is not a designed fade is a bug (often a scene whose `show()` window has a gap).
- **Loudness**: -14 LUFS +/- 1.5 for social; true peak <= -1.0 dBTP. No audio stream on a social video = fail.
- **silence_duration > 0.6 s**: fine in a designed gap; otherwise a missing audio layer.

## Visual checklist
1. First frame is a hook (not blank, not a logo card); text legible at thumbnail size.
2. No text beyond the safe zone (9:16: top 13%, bottom 25%, right 14% clear).
3. Longest line fits without clipping; no overlap between layers at any second in the contact sheet.
4. Contrast OK on every scene; brand colours and logo exact and uncorrupted.
5. Each scene has a visible change within 2 s; no dead frames.
6. Last 1.5 s is a held CTA with contact method readable.
7. Spelling of names, suburbs, prices and phone numbers checked against the brief character by character.

## Spec checklist
| Platform | Aspect | Size | Length | Codec |
|---|---|---|---|---|
| Reels/TikTok/Shorts | 9:16 | 1080x1920 | up to 60-90 s (ads: 15-30 s best) | H.264 yuv420p, AAC 48k, 30 fps |
| Feed | 1:1 or 4:5 | 1080x1080 / 1080x1350 | 15-60 s | same |
| YouTube | 16:9 | 1920x1080 | any | same |
File size under 100 MB for easy upload; `-movflags +faststart`.

## Claims audit (always)
List every fact, number, price, testimonial, guarantee and result in the video and tick the source (client brief / supplied asset). Anything without a source gets removed or replaced with a placeholder, and the placeholder list goes to the user.

## Fix loop
Change one thing at a time, re-render only the affected range (`--from/--to`), re-run qa.sh on the final.
