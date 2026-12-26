---
name: ai-footage-shots
description: Decide whether and how to add AI-generated shots (image-to-video, text-to-video, generated stills) to a from-scratch video. Use only when the user wants generated footage. Covers cost guards, approval rules, prompt structure, consistency, cleanup, and honest labelling. Default is not to generate.
---

# AI footage shots

## Gate (do this first, every time)
Generated shots cost credits and can look fake. **Do not generate anything unless the user has approved it AND given a spend cap.** Estimate cost with the provider's estimate tool first (for example `estimate_image_cost` / `estimate_video_cost` when a Higgsfield-style connector is available), tell the user the number and the number of shots, and wait. If the connector is disconnected or the user declines, finish the video with code-drawn visuals and client photos; that is a normal outcome.

## When generation is worth it
Abstract backgrounds, texture plates, establishing atmosphere, product-free mood shots. Not worth it: the client's actual cars/work (use real photos), results/before-afters (never generate), faces/testimonials, text in frame (render text with the engine instead), brand logos.

## Prompt structure
`subject + action + camera + lighting + style + constraints`. Example: "close-up of water beading on dark glossy car paint, slow dolly right, soft overhead studio light, shallow depth of field, photorealistic, no text, no logos". One idea per shot, 3-5 s, vertical if the video is vertical. Describe motion explicitly and keep it modest; large motion warps.

## Consistency
Generate stills first, approve one, then animate from it (image-to-video). Reuse the same style words and seed where available. Colour-match shots with one `eq`/curves pass.

## Cleanup and use
Trim the first and last 0.3 s (artefacts), overlay engine text, add grain/vignette lightly to unify with other layers, check hands/reflections/plates for warping, discard any shot showing garbled text or invented logos.

## Honesty
Label generated content when platform rules require it (many platforms have an AI-content label); never present generated imagery as a real job, real car, real result or real person. Keep a log: prompt, tool, cost, date.
