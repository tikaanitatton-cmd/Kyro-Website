# PART B. SHORT-FORM EDITING (Reels, TikTok, Shorts, UGC and performance ads, clip-mining)

### 1. THE CORE MODEL: A SHORT IS A RETENTION MACHINE

- One idea per short; it must be nameable in one sentence. A second idea becomes a second video. [iart-tiktok/short-form-video] [js-commit-video-editing/shorts]
- Open a loop in the first ~3 s, close it last. Never answer the hook early and never bury the payoff under setup. [iart-tiktok/short-form-video] [yaxeen-storytelling/storytelling-hooks]
- Edit the *retention curve*, not the cut. The hook gates everything after it, so fix it first. [iart-tiktok/short-form-video]
- Hook must be a visual AND a line on frame one, specific to this footage (not generic, not a result you weren't given). [vidmoat/shortform-strategist] [yaxeen-storytelling/storytelling-hooks]
- Never open with greetings ("hi guys", "welcome back", "in this video"), a logo/branded intro, a fade-up from black, or >0.3 s of silence. Start on the hook sentence even if it was said late in the take; reorder. [viprasol/retention-reel] [iart-tiktok/short-form-video] [vidmoat/shortform-strategist]
- Sound-off is the default: ~85% watch muted per iart, so burn captions and put the hook as on-screen text by frame 1. [iart-tiktok/short-form-video] [vidmoat/shortform-strategist] [lowdevco/clip-forge]
- Evidence vs craft honesty: platform guidance supports "state the point in first 3 s, captions, sound, vertical and sharp, ~20-35 s default length". Zoom frequency, SFX choice, loops are convention, not proof. [lowdevco/clip-forge]
- Retention targets quoted: ~70%+ average view-through for distribution; ~87% decide inside 3 s; an interrupt about every 4 s held ~58% vs ~41% static talking head (iart's own unsourced stats; treat as directional). [iart-tiktok/short-form-video]

#### Structure and timings (several skills; they differ slightly)

| Beat | [viprasol/retention-reel] (% of length, 15-60 s) | [iart-tiktok/short-form-video] (20 s example) | [viprasol/clip-miner-pro] (clip from long video) |
|---|---|---|---|
| Hook | 0-6%, text ≤7 words, lands by 1.5 s | 0-1 s | 0-10%, hook title on screen 0-2.5 s |
| Setup / loop-open | 6-18% (number, question, contrast, stakes) | 1-4 s | context 10-20%, minimum needed |
| Body | 18-76%; one idea per beat, each 3-6 s | 4-17 s | story/value 20-85%, trim tangents |
| Payoff | 76-92% | 17-20 s (close or loop to frame 0) | 85-95% |
| End | last 2 s CTA or loop-back | - | last 2 s CTA "full episode: title" |

- Scale the *body*, never the hook: a 60 s short has the same ~1 s hook with more beats. [iart-tiktok/short-form-video]
- Alternate formulation: hook 0-3 s → one line of context 3-6 s → payoff → CTA last. [vidmoat/shortform-strategist]
- Hook-lab/Hook-first-3-s: first 3 s are a separate edit. Record the viewer benefit, the open question, the visible evidence by second 3, and which scene pays it off; reject vague teasing and promises the footage can't keep. Build 3 materially different rough openings from the same truthful speech and compare topic clarity, curiosity, muted comprehension. [nateherk/short-form-edit]
- The 4-second test (from one creator's channel data): promise AND first payoff (the number/result/surprise) must both be spoken by ~4 s; no drawn-out setup clause before 6 s; prefer <20 s when the story fits. [coleygrantham/edit-shorts]
- Hook within the first 2 s for Shorts; a sentence starting "so/and/for example" is a continuation, not a hook; the short may open on a later passage and go back. [js-commit-video-editing/shorts]
- Open on the sharpest, most active picture; hold a strong first frame. [js-commit-video-editing/shorts] [iart-tiktok/short-form-video]
- Hook text overlay and spoken line must *complement*, never duplicate (overlay names the audience or carries the number; spoken line carries the claim). Deliver all three hook layers: first frame, spoken line, overlay. [yaxeen-storytelling/storytelling-hooks] [agricidaniel-claude-shorts] (hook overlay lines should not repeat first spoken words)
- Hook has two jobs: stop the scroll AND filter for the right viewer (qualifying words like "freelancers" cost reach but buy retention). [yaxeen-storytelling/storytelling-hooks]
- End on the payoff; nothing after the payoff (no outro). Close every loop you open. Bookend: repeat a key phrase/number from the hook in the last line. [viprasol/retention-reel] [yaxeen-storytelling/storytelling-hooks]
- Loops: match last frame to first (same composition/colour) or make the last line feed the first word; no fade at the seam; a hard cut on matched frames; no builds/drops/cards that mark a beginning; trim music to whole bars with no fade; keyframed motion must return to start value. [iart-tiktok/short-form-video] [vidmoat/seamless-loop] [viprasol/retention-reel]
- CTA: one only, matched to goal (follow/save/comment/share), folded into the bookend line. Not in first half; not "swipe up" on TikTok (platform button is the action). [yaxeen-storytelling/storytelling-hooks] [vidmoat/shortform-strategist] [vidmoat/ugc-creator]

---
### 2. DURATIONS, FORMAT, ENCODING, LOUDNESS

- Canvas 1080x1920, 9:16, 30 fps typical (60 for some). 4K variant 2160x3840 is offered by [js-commit-video-editing/shorts] and [coleygrantham/edit-shorts] (2160x3840 @30).
- Length sweet spots: 15-60 s, peak engagement 25-40 s, candidates 15-55 s, TikTok-preferred 21-34 s [agricidaniel-claude-shorts]; 20-60 s clips, podcast stories 30-90 s [viprasol/clip-miner-pro]; 20-40 s reels sweet spot, 15-60 total [viprasol/retention-reel]; a tight 25 s beats a padded 55 s; Shorts may run to 3 min but that's not "a Short" [js-commit-video-editing/shorts]; ~20-35 s safe default [lowdevco/clip-forge]; action clips can be as short as 12 s [lowdevco/clip-forge].
- Platform duration caps given: YouTube Shorts 60 s [agricidaniel-claude-shorts] (Shorts up to 3 min in [viprasol/platform-pack] and [js-commit-video-editing/shorts]: **disagreement**, newer sources say 3 min); TikTok 60 s (3 min with account) [agricidaniel] vs 10 min via API [viprasol/platform-pack]; Reels 90 s [agricidaniel] vs 3 min recommended [viprasol/platform-pack]; Snapchat/Pinterest/WhatsApp 60 s (marked contested) [viprasol/platform-pack]. Caps move; verify before relying.
- Encoding per platform [agricidaniel-claude-shorts/platform-specs]:
  - YouTube Shorts: H.264 High 4.2, ~12 Mbps target (max 14), AAC 192k @48 kHz, yuv420p, MP4 faststart, ≤256 MB.
  - TikTok: H.264 CRF 18, preset slow, max 10 Mbps, AAC 128k @44.1 kHz, ≤287 MB.
  - Instagram Reels: H.264 High 4.2, ~4.5 Mbps (max 5), AAC 128k @44.1 kHz, ≤250 MB.
  - GPU alt: h264_nvenc preset p5 tune hq, 5-10x faster.
- Ghost-editor delivery master: H.264 8-bit, CRF 16 capped 20 Mbit/s, 1080x1920 30 fps High@4.2 BT.709; re-encode 10-bit HEVC masters (animated grain can balloon to ~50 Mbit/s). [kurbaitaev/ghost-editor]
- Loudness: **-14 LUFS, -1 dBTP** for social [agricidaniel] [viprasol/*] [mg-studio/video-pipeline]; ffmpeg `loudnorm=I=-14:TP=-1:LRA=11`. Talking-head working level: voice at **-16 LUFS** in prep, then -14 on delivery [kurbaitaev/ghost-editor] (QA tolerance ±1.5 LUFS, TP ≤ -0.5). Longform -16, broadcast -23/-24 [mg-studio/video-style] [viprasol/ad-ladder]. Also -14 LUFS for YouTube [js-commit-video-editing/shorts].
- Music bed: 20-24 LU under voice, ducked, drop 0.5 s before payoff [viprasol/retention-reel]; ~13 dB under voice [coleygrantham]; 22-26 LU for UGC [viprasol/ugc-ad-matrix]; ~-22 dB under voice, ≈-20 dB default in mg pipeline [mg-studio]. Music must duck under every spoken line; QA SFX stem excludes the bed. [kurbaitaev/ghost-editor]
- SFX density: ~10-15/min on a retention reel [viprasol/retention-reel]; ~4/min on SaaS demos [viprasol/saas-launch-demo]; ~12/min fitness [viprasol/fitness-video]; calibration from 6 top reels: audible SFX ~0.4-0.9 per 10 s on graphics, not on every cut. [kurbaitaev/ghost-editor] Whoosh peaks ~0.12 s before the cut. [coleygrantham] Align *audible impact peak* with the visual landing within two frames. [nateherk/short-form-edit] SFX targets vs voice p95 peak: ui ≈ -14 dB, whoosh -12, impact -8, meme -3. [kurbaitaev]
- Strip metadata (phone clips carry GPS). [js-commit-video-editing/shorts]
- Post-export validation: playable, 1080x1920, audio present and non-silent, size within limits, H.264, duration 3-90 s. [agricidaniel-claude-shorts]

---
### 3. PACING AND CUT CADENCE

- A visual change every ~2-4 s (cut, punch-in, b-roll, SFX, caption pop, angle). Uneven intervals read as momentum; a metronome reads as boredom. [iart-tiktok/short-form-video]
- Retention reel: average shot length 1.5-3 s; vary (4 s hold on emotional line, 1 s snaps in lists); something changes every 1.5-3 s. [viprasol/retention-reel]
- Shortform strategist: 1.5-2.5 s average; some visual change at least every 3 s through first 15 s; first cut lands before 3.0 s. [vidmoat/shortform-strategist]
- Kinetic-reel: new picture every 1.5-4 s, about half speaker/half graphics; one phrase (1.5-4 s) = one scene, cut 0.05-0.15 s before the next phrase; first graphic by ~2 s; leave 1-2 shots with no text; end on speaker with a closing word or CTA. [aminulzisan/kinetic-reel-editor]
- UGC ad: ASL 1-2.5 s; a change at least every 2 s. [viprasol/ugc-ad-matrix]
- Clip-miner-pro (podcast clips): ASL 2-4 s; punch-in/reframe every 2.5-3 s on a single wide speaker. [viprasol/clip-miner-pro]
- Ghost-editor calibration of top reels: 113 of 119 transitions were hard cuts; median shot ~3 s; B-roll 20-35% of runtime; default to restraint; at most 3 comic punch-ins per reel; hide jump cuts with 0.2 s dissolves or shot-size change, not a zoom on every cut. [kurbaitaev/ghost-editor]
- JS-commit framing variety: change framing every few seconds; no shot >~8 s, none <1 s (sub-second reads as glitch). Face-only shots ≤20% of runtime. [js-commit-video-editing/shorts]
- Nate: "1-2 s event" guideline is not a metronome; vary rhythm in clusters (discoveries → anticipation → payoff); one jaw-dropper per ~5 s in the legacy scaffold; payoff reveal holds ≥1 s (ideally 1.5 s); no dead frames. [nateherk/short-form-edit] [nateherk/short-form-video]
- Punch-in: scale ≈1.07-1.12x, alternate sizes (1.12 / 1.07), never closer than ~2.4 s apart, start 0.05 s before the key word; aim at the face. [viprasol/retention-reel] [iart-tiktok]
- Pause handling: auto-cut pause threshold 0.3 s (retention-reel), 0.35 (clip-miner-pro), 0.25 (UGC), 0.6 (micro-drama; pauses are acting). [viprasol/*] Pauses >0.45 s collapse to 0.18 s [coleygrantham]; pauses >~1 s removable, <0.5 s keep as rhythm [kurbaitaev/take-selection]; tighten removes silences >0.7 s [lowdevco]; tight cut keeps pauses ≤0.28 s with edges in silence [mg-studio]. **Disagree-ish:** do not remove every pause (breathless) [viprasol/retention-reel].
- Cut points on word times, not segment times: start = first word minus 0.10-0.15 s; end = last word plus 0.20-0.30 s but before next word; leave ~0.2 s breath between sentences. [kurbaitaev/take-selection] [kurbaitaev/ghost-editor]
- Hook sentence cut tail/head: 0.15 s air each side [lowdevco/podcast]; +300 ms after last word [agricidaniel/snap_boundaries]; fade joins 8 ms and move cut to quietest 10 ms [js-commit-video-editing/shorts].
- Cutting picture and voice separately: snap every segment to frame grid and cut both at the same times or voice drifts early (43-54 ms over 23 pieces). [kurbaitaev/ghost-editor]
- Transitions: cut is default; one transition kind per reel; transitions only on real view changes. [viprasol/retention-reel] [coleygrantham]

---
### 4. CAPTIONS

Universal rules
- Word-level timestamps from real transcription, never even-split. [iart-tiktok/caption-animation] [agricidaniel] [brookejlacey/boring-tools]
- Readability over style: bold sans, stroke/shadow, high contrast. [iart-tiktok/caption-animation]
- Fix the transcript before rendering; a misspelled headline or "$66" read as "six dollars" is the worst error. Whisper number words and names need manual fix lists; re-transcribe after mix changes. [aminulzisan] [coleygrantham] [yerinsabraham/video-edit]
- Burn-in for social AND ship sidecar SRT/VTT for accessibility/SEO. [iart-tiktok/caption-animation] [viprasol/retention-reel]
- Captions never cover the face; check placement against face track. [kurbaitaev] [viprasol] [yerinsabraham]
- One-word captions strobe: hold each word until next arrives when gap <0.28 s. [brookejlacey/boring-tools] Min dwell 0.3 s, a word needs 0.12 s inside its piece, caption dwell measured on screen time. [coleygrantham]
- Remove fillers (um, uh, you know, like, basically…) in captions; keep timestamps. [agricidaniel]

Words per line / sizes (per skill; they differ)
| Skill | Words per caption | Size / look | Position |
|---|---|---|---|
| [iart-tiktok/caption-animation] | 1-4 per page; combine window ~200-500 ms word-by-word, ~1000-1500 ms phrases | 56-80 px (≈8% of height), min 45; 2-6 px stroke + shadow; active word one accent colour; spring pop 0.6→1 | ~62-70% down; clear bottom ~280 px; inside centre 80% width |
| [iart-tiktok/short-form-video] | 4-7 words per line | high contrast | inside 900x1400 box |
| [agricidaniel/caption-styles] Bold | 2-3 words/page, 800 ms | Montserrat Bold 72 px, UPPERCASE, white with yellow #FFD700 active, 3 px black outline; spring {mass 1, damping 12, stiffness 200} | 350 px from bottom |
| Bounce | 1-2 words, 600 ms | Bangers 84 px, uppercase, rotating bright colours (cyan, magenta, lime, yellow, orange, hot pink), 4 px outline; scale 70%→~120%→100%, damping 8 | 350 px from bottom |
| Clean | 3-5 words, 1500 ms | Inter Bold 56 px, case kept, soft shadow, fade-in 6 frames | 350 px from bottom |
| [viprasol/retention-reel] | 1-3 words, ≤17 cps | hormozi preset, keywords highlighted | within 10-85% height, right 12% clear |
| [viprasol/ugc-ad-matrix] | 2-3 words, ≤15 cps | boxed/hormozi | Meta ads: top 14%, bottom 35% unsafe |
| [viprasol/clip-miner-pro] | 2-3 words, ≤17 cps | hormozi/boxed + speaker lower-third first appearance | dodge face |
| [vidmoat/long-to-shorts] | 3-4 words a line | | y ≈ +0.2H, above bottom 22% |
| [vidmoat/shortform-strategist] | 2 lines max | | y ≈ +0.2H |
| [vidmoat/ugc-creator] | ≤2 lines, ~20 chars/s | native word/phrase captions | face-free middle band |
| [nateherk/short-form-video] (legacy) | per-word karaoke | Montserrat 900, 46-58 px, white; active word 1.08x pop + accent; text-shadow layers not -webkit-text-stroke; no pill; 0.08-0.12 s pops | |
| [coleygrantham/edit-shorts] | ≤4 words UPPERCASE | dark pill, one key word in brand accent every caption | on the seam (split) or y 2560 on 2160x3840 canvas; ≤1700 px wide |
| [mg-studio/video-captions] | 2-4 word phrases | Inter SemiBold 600, sentence case, white, soft shadow; only keywords change to accent with 1→1.12→1 pop; max 1 keyword per phrase; size 0.062 of width | y ≈ 0.72 height / below the chin |
| [kurbaitaev/ghost-editor] | "chest" style: 6 words/30 chars max; `group` default 3 words, also breaks on punctuation and pauses >0.6 s | captions ≥48 px and ≥3:1 contrast (OCR-checked) | never over a face |
| [lowdevco/clip-forge] | word-by-word; styles bold/clean/neon/fire | render keeps text in x 60-890, y 290-1250 | |
| [aminulzisan/kinetic-reel-editor] | 1-3 BIG hero words + small lead/tail words (kinetic); other styles caption nearly every word | hero words land up to 0.1 s early, never late | `y:"head"` above head or y 0.74; never across the face |

- Style meaning: Bold = business/education/motivation; Bounce = entertainment/reactions; Clean = professional/interviews/calm. [agricidaniel/caption-styles]
- Highlight rule: one accent colour for the active word; never animate every word's colour at once. [iart-tiktok/caption-animation]
- Gaming / no-voice clips need no captions; talk always needs them. [lowdevco/clip-forge]
- Use Pillow/pre-rasterised text when ffmpeg lacks drawtext/libass; proportional outline floor (fixed 6 px closes counters of 34 px type). [brookejlacey/boring-tools]
- Light accents (lime/yellow) need dark text on pills. [kurbaitaev/ghost-editor]
- Burned captions defaults at y +0.3H sit on the UI edge; pass y explicitly. [vidmoat/reframing]

---
### 5. SAFE ZONES (1080x1920) — compare before choosing

| Source | Top | Bottom | Left | Right | Notes |
|---|---|---|---|---|---|
| [agricidaniel/platform-specs] TikTok | 150 | 320 | 60 | 120 | median of community measurements |
| same, YT Shorts | 150 | 350 | 60 | 150 | |
| same, IG Reels | 210 | 340 | 40 | 100 | |
| same, "universal" | 210 | 450 | 60 | 150 | safe area ≈870x1260 |
| [iart-tiktok/short-form-video] | ~120 | ~320 | - | ~120 | universal safe box 900x1400 |
| [vidmoat/shortform-strategist] | TikTok ~140 / Reels ~220 | ~400 / ~420 (22%) | 60 | ~180 | text between 0.12H and 0.78H; faces in 900x1400 centred box (convention only) |
| [vidmoat/ugc-creator] | y ≥269 | y ≤1248 | x ≥65 | x ≤940 | stricter union of TikTok and Reels; designed to both |
| [viprasol/platform-pack] conservative rule | 13% | 75% height line | | right 14% | shorts: top 13/bottom 22/right 14; reels 12/18/6; tiktok 6/25/14 (%) |
| [js-commit-video-editing/shorts] YT app | top ~8% (y0-154) | bottom ~22% (y1498+) | | right ~13% (x940+) | |
| [lowdevco/clip-forge] | y 290 | y 1250 | x 60 | x 890 | |
| [coleygrantham] YT Shorts 2160x3840 | | nothing important below y 2880 | | keep out of right rail; overlays ≤1660 px wide centred x 1000 | |

Takeaway: design to the stricter union: text between ~13% and ~75-78% of height, out of right ~13-14%; faces/subject in centre ~900x1400. [viprasol/platform-pack] [vidmoat/shortform-strategist]. Facecam eyes AND mouth above the bottom UI line. [coleygrantham]
Phone-size legibility: the thing demonstrated must read at ~270x480 px. [coleygrantham]

---
### 6. REFRAMING 16:9 → 9:16

- Never letterbox 16:9 into 9:16 (fills only ~32% of the frame). Punch in and follow the subject; blurred-pad is a last resort, then zoom ≥1.5-1.6x and hold the hook the whole clip. [vidmoat/reframing] [vidmoat/shortform-strategist] [lowdevco/clip-forge]
- Face-following crop, one pass per clip; don't hand-keyframe shot by shot (drifts). [vidmoat/reframing] [vidmoat/long-to-shorts]
- Fill the screen: layout priority `center`/`speaker` first, `blur` last; a small picture floating in blur is the clearest sign of low effort. [lowdevco/clip-forge]
- Layout table [lowdevco/clip-forge]: speaker crop on face; stack (two speakers one over the other, captions on the seam, safest for conversations of 2); split (facecam top, game/screen below); center with focus_x/focus_path; blur zoom 1.0-2.5. 3+ people in a wide shot: speaker with path (stack shows only 2). No faces: blur zoom 1.0-1.3. Tracker (mouth movement heuristic) can pick wrong speaker → fall back to stack or center.
- Podcast two-person: follow active speaker; or stack2 top/bottom when both react. [viprasol/clip-miner-pro]
- Content-type detection: talking-head → face-tracked centre crop; screen → letterboxed framed layout with dark padding (cursor tracking, zoom 0.55); podcast → side-by-side speaker tracking or centre crop. [agricidaniel-claude-shorts] (note: agricidaniel's dark-padded screen layout vs vidmoat's "never bars"; blurred fill preferred by others.)
- Screen recordings: zoom so the discussed area reads on a phone (UI text ≥~24 px at 1080p before zoom-out). If no zoom is readable, frame the presenter instead. [lowdevco/tutorial] [viprasol/saas-launch-demo]
- Split with facecam: screen band above facecam; band must stay above OS taskbar and clear of the recorded facecam (double-face problem); facecam never scaled by zoom or resized mid-shot. [coleygrantham]
- Reframe before captions/titles are placed. [vidmoat/reframing]
- Measure, don't type, geometry (subject edge/headroom), detect faces on a SQUARE crop, resolve phone rotation metadata first. [brookejlacey/boring-tools]
- Face budget: face-only shots ≤20% of runtime; fill with b-roll that matches words (no visible lip-talk in swapped b-roll); stack face-over-subject doesn't count. [js-commit-video-editing/shorts]; talking head vs b-roll: ghost-editor says full-screen B-roll ≤25%, speaker face on screen ≥65%, ≤3 inserts per minute, frame inserts (PiP/polaroid/split) so the face stays on screen. **Disagree:** js-commit wants the face ≤20% on screen; ghost-editor wants face ≥65% (different genres: finished long-form vs raw selfie).
- Face-mode choreography (legacy): face wrapper animates between bottom-half (scale 0.5625 at y 1136) and fullscreen (scale 1.7778), 0.32 s expo.inOut, starting 0.15 s before the new scene content lands; never snap; add a feathered seam 60-100 px at y=960. [nateherk/short-form-video]

---
### 7. CLIP-MINING FROM LONG VIDEO

Pipeline (common shape): preflight → transcribe (word-level; faster-whisper large-v3 or small) → detect content type → score 8-12 candidates → present table → user approves → snap boundaries → extract → reframe → caption → export → validate. [agricidaniel-claude-shorts] [lowdevco/clip-forge] [viprasol/clip-miner-pro] [js-commit-video-editing/shorts]

Scoring rubrics (pick one, they overlap):
- [agricidaniel/scoring-rubric] 0-100 weighted: Hook 0.30, Standalone coherence 0.25, Emotional intensity 0.20, Value density 0.15, Payoff 0.10. Minimum score 60 to keep. 8-12 candidates from a 30-60 min video; sweet spot 15-55 s (peak 25-40 s); spacing ≥2 min apart; avoid 5 clips on the same subtopic.
  - Hook archetype scores: bold/contrarian 80-100; curiosity gap 75-95; value promise 70-90; pattern interrupt 70-90; payoff preview 65-85; mid-action start 60-80; hidden knowledge 60-80; weak/generic ("so today I want to talk about") 10-40. Boosters +5-10: specific number, named entity, implied personal experience ("I tested…").
  - Coherence red flags: "as I mentioned earlier", "going back to", dangling pronouns, cut mid-sentence. Value density penalty if >30% filler/tangent. Payoff: punchline/reveal 85-100, specific CTA 75-90, natural stop 65-80, trails into next topic 40-60, cut mid-thought 10-30.
  - Hook overlay: line 1 4-8 words (large white), line 2 3-6 words (smaller cyan); must complement the audio.
- [lowdevco/clip-forge] 100 pts: Hook 30, Payoff 25, Stands alone 20, Emotion 15, Pace 10. 8-12 candidates (20-60 s; action 12 s+), no overlaps, **honest scores** (three good moments = three high scores, not twelve 85s). Always stop for user approval before rendering.
- [viprasol/clip-miner-pro] starts on hook sentence (claim/number/question/contrast/story start), one idea, ends on payoff; 5-15 clips; reject clips needing earlier context; vary topics and emotion; never splice into a new claim (Frankenbite).
- [js-commit-video-editing/shorts] scout proposes word-precise cut lists; each short takes a different passage and search phrase; "different angles, not trims"; every pronoun's antecedent inside the short; restore setup sentence a payoff depends on; read it as prose before rendering; never render all unasked.
- [vidmoat/long-to-shorts] one coherent idea with payoff at the requested length (don't force 30-60 s); if the requested moment isn't in the source, say so and change nothing.
- [brookejlacey/boring-tools] has a clip_rank script (not read in detail).

Strong moment types (podcast): bold/contrarian claim, surprising number, confession or story with a turn, clear 3-step how-to, punchline. Start on the hooking sentence, not the question that led to it; end on payoff, not a trailing "so yeah". Run audio-peak analysis (laughs, raised voices) as a second opinion. [lowdevco/podcast]
Tutorial: one complete unit (tip, mistake+fix, before/after); drop passages that depend on earlier steps; lead with result. [lowdevco/tutorial]
Gameplay: start 8-20 s before the peak to show the situation and end 2-4 s after the result lands; use kill-feed/scoreboard region-of-interest change counts; ending often holds the win/death; don't run into the creator's end card. [lowdevco/gameplay]
Sports: start 6-12 s before the scoring play, end on celebration 3-5 s after, before the replay; scoreboard changes lag the play by ~5-25 s; 15-35 s typical; crowd/commentator loudness sustained, not whistles. [lowdevco/sports]
Reveal clips: start 5-10 s before the reveal; verdict clips start on its first sentence. [lowdevco/video]

Boundary snapping [agricidaniel/snap_boundaries]: snap start to nearest word boundary (prefer sentence starts); extend end to next sentence terminator if within 3 s; +300 ms padding after last word; use ffmpeg silencedetect to find a natural pause; enforce min 5 s / max 60 s; clamp to bounds. Extraction by stream copy is near instant, then re-encode in render. Cut on word boundaries from transcript, quietest 10 ms, 8 ms fade [js-commit-video-editing/shorts]; start on word start minus 0.10-0.15, end plus 0.20-0.30 [kurbaitaev/take-selection]. If a Whisper word is suspiciously long, find the real sound with silencedetect (noise -32 dB, d 0.25). [kurbaitaev/take-selection]

Multi-take talking-head recordings: transcribe everything; number the script sentences; tag takes; pick fluent, meaning-matching, later-over-earlier; when sentences 5-8 come in one breath, take the run as one segment (one cut not four); never cut from a restarted take; prefer fewer real look-aways (eyes off lens >0.5 s or head turn >12°) but keep blinks/quick glances on screen; cover only real look-aways, cheapest fix first (trim, tight crop punch, hold graphic, framed insert, full-screen stock last). [kurbaitaev/ghost-editor] [brookejlacey/boring-tools] [yerinsabraham/video-edit]
CTA lines moved to the end automatically; clips ordered in recording order. [yerinsabraham/video-edit]

Rights: only clip videos you own or may reuse; say once that re-uploading someone else's channel needs permission. [lowdevco/clip-forge]

---
### 8. HOOK FORMULAS AND CATEGORIES

[rediumvex/viral-hooks] 100 formulas across 10 triggers: Curiosity Gap (001-010), Contrarian/Pattern-interrupt (011-020), Authority & Proof (021-030), Emotional Trigger, Listicle & Value Stack, Question Hooks, Story & Narrative, Negation/Myth-buster, Specificity & Data, Personal Confession. Workflow: output 3 hooks, one stop-scroll category (negation/specificity/question) + one retention category (story/confession/emotional) + one free pick; filled hooks under 12 words; platform-native tone (TikTok/IG casual, LinkedIn punchy, YouTube title-style, X short contrarian). Example frames: "Nobody talks about [X] in [niche]", "Stop [common advice]", "I tried [thing] for [N] days", "I tested [N] ___, only one worked". Needs `hooks-database.md` (203 lines; templated, not read in full beyond cat 1-3).

[iart-tiktok/short-form-video] 4 patterns: open loop; direct promise ("3 ways to ___ in 30 seconds"); pattern interrupt (snap-zoom/whip-pan/visual mismatch in frame 1); negation.

[agricidaniel] archetype list above (§7).

[yaxeen-storytelling/storytelling-hooks] six levers: curiosity gap, emotional mirror, conflict engine, relatability (within audience), pattern+surprise, three-act. Stack 2-3 per hook; label them; produce 5+ variants and pick one. Visual first-frame patterns that work muted: mid-action interrupt, odd object, before/after split, receipt/proof shot, POV of the problem. Scripts run 3-6 lines (~20-45 s at ~2.5 words/s). Specific numbers and time gaps sharpen hooks. Hook must not answer its own question; one gap per hook.

[viprasol/hook-lab] Opening treatment: white flash + boom + ~30% snap zoom at 0.0 s, red hand-drawn circle at 0.4 s, hook text in red box, then clean captions after 3 s. Make 3 A/B variants: question hook, bold claim, result-first. (Skin-based, relies on video-studio-core.)
[viprasol/retention-reel] hook text ≤7 words that promises payoff; on screen from 0.0 s to ~2.4 s; first spoken word ≤0.3 s; no greeting. UGC: hook text ≤6 words from 0.0 s.
[nateherk/short-form-edit] avoid mandatory STOP stamp or a 0.3 s effect; vary the device between reels; first frame immediately meaningful; hook must work muted; first spoken word must survive the impact SFX; keep one main open loop and at most one secondary; close the promised lesson before the CTA. Don't invent product results.
[coleygrantham] hook card up from frame 0 for 2.6 s; hit SFX on frame ~1; ~7% camera punch easing out over 0.4 s; whole-frame shake was too much.
[lowdevco] headline 3-8 words shown for first ~3.5 s, one or two *accent* words; must be true to the clip. Title <60 chars, 3-5 hashtags (one broad, rest specific). [agricidaniel] hook overlay occupies top ~200 px zone for first 3.5 s.

---
### 9. EDIT STYLES, GRAPHICS, B-ROLL (what to do beyond the cut)

- Restraint: three well-placed beats in 30 s feel edited; ten feel like a filter. Slow motion at most once per clip on the payoff; callouts 1-3 words, ≤2-3 per clip, only what frames/transcript show. [lowdevco/clip-forge]
- clip-forge edit presets: hype (gameplay/sports), premium (default), story (podcasts, zoom cuts on sentence changes), clean (tutorials/serious), raw. [lowdevco/clip-forge] Check frames of every rendered clip (headline at ~2 s, a beat, the last second). Clip must end on payoff, not end card.
- One graphic idea per line; lists become typography or one props scene, not three 0.5 s clips. [kurbaitaev/ghost-editor] [aminulzisan]
- Hero word selection: pick the word that carries the point ("3x sales" not "90 days"); match visual meaning (negatives look negative: red, dust, slam). Use special animations (letters/slam/wipe/count) on ≈1 in 3 headlines; several in a row looks like a template. [aminulzisan/kinetic-reel-editor]
- Don't re-state the same words as headline a third time; graphics should show the example, evidence or consequence. [nateherk/short-form-edit]
- Cards are temporary: one at a time, ~3 s, cleared at next section; reading time for text-led cards: 0.6 s + 0.25 s/word, ≥1 s, 2-6 words per card, entrance ≤0.4 s not counted. [coleygrantham] [vidmoat/text-led-video]
- Text-led (no speech): write the copy; one entrance style, stronger one for the climax; pace like a trailer (build, pause, hit); a sentence lives in ONE text clip; text over footage needs plate/scrim. [vidmoat/text-led-video]
- Memes/reaction sounds 1-3 per minute on punchlines, never on top of a word, none twice in a reel; likely other people's media (YouTube Content ID risk). [kurbaitaev/ghost-editor]
- B-roll order of preference: user's own frames/footage, AI or stock stills in one frame language, stock video last and only framed; consistent grade vs plate; one shot per idea. [kurbaitaev/broll] Generated shots must never pose as proof of a real event/product/metric. [mg-studio/video-generate]
- Source accuracy: every on-screen word is from the transcript or a sourced fact; don't invent claims, counts, handles. [mg-studio/video-pipeline] [brookejlacey/boring-tools] [lowdevco/clip-forge]
- Credit other creators with @handle when their posts appear. [yerinsabraham/video-edit]
- Micro-drama: episode 60-120 s; cold conflict/recap first 3-5 s; cliffhanger last 3-8 s; ASL 1.5-3.5 s; open in conflict within 3 s and end on open question; subtitles sentence case inside 10-85% height; consistent look across episodes. [viprasol/micro-drama]
- Trailer/teaser: 3 acts; teaser 30-60 s, trailer 90-150 s; act 1 holds 3-5 s, act 2 2-3 s, act 3 0.5-1.2 s on the beat; 0.5-1 s near-silence before the drop; cards ≥1.5 s and ≤4 words; flashes <3/s. [viprasol/trailer-teaser]
- Before/after: wipe slider reveal with labels and a ding on the reveal; only with real before/after. [viprasol/before-after]
- Fitness: hook = hardest rep or promise; per-exercise 25% each; cut on rep top/bottom; never speed up demo reps; timers must match real intervals; no medical claims; ASL 1.5-3 s. [viprasol/fitness-video]
- SaaS demo: outcome on screen within first 2 s; outcome 10 / problem 10 / walkthrough 60 / result 10 / CTA 10 (%); ASL 3-6 s; 2-4x speed through boring steps; hide PII; CTA holds ≥2 s; no grade on UI. [viprasol/saas-launch-demo]
- Platform pack: one master → per-platform files; always `-14 LUFS / -1 dBTP`; run QC per file; `qc.py --plan` false-fails on reframed outputs (known). [viprasol/platform-pack]

---
### 10. ADS: UGC / PERFORMANCE AD RULES

- Product or key claim visible/spoken by **3.0 s**; hook finished by 6 s; length 21-34 s default (TikTok reported conversion window) plus a 9-15 s cutdown; several scenes (talking head, demo, close-up, reaction); at least 720p. [vidmoat/ugc-creator]
- Beat order: hook → problem → product → demo → result → proof → offer → CTA; solution shorter than problem+agitation. [vidmoat/ugc-creator]
  - Viprasol version (% of 20-30 s): hook 0-12 (thumb-stop in 1-1.5 s), problem 12-25, demo 25-60 (B-roll every 1.5-2 s), proof 60-80, offer+CTA 80-100. [viprasol/ugc-ad-matrix]
  - Ad-promo: product or problem in first 2 s (not a logo); feature beats = close shot + 3-5 words naming the benefit; CTA over picture in last 1.5-2.5 s, not black; hit stated duration exactly. [vidmoat/ad-promo]
  - Ad director: attention in 3 s, brand in 5, one action at the end; each shot needs a purpose; don't impose universal cut counts; protect product shape/colour; check product orientation (0/90/180/270 rotation). [vidmoat/ad-director]
- **Test matrix**: 3-5 hooks × 1 body × 1-2 CTAs = 3-10 ads. Hooks differ by *angle* (pain, result, curiosity, social proof), not wording. Body and everything after the hook identical so the test is fair; swap only first 2-4 s. Name files by matrix cell (brand_ugc_h1-pain_b1_c1_9x16_captions.mp4) and keep a matrix.md. Judge by 3-s views (thumb-stop), hold-to-50%, CTR, CPA per hook. [viprasol/ugc-ad-matrix] [vidmoat/ugc-creator]
- Versions per ad: 9:16, 4:5, 1:1; captioned, clean (no graphics) and raw for Spark/Partnership ads; textless and caption files for TV. [viprasol/ugc-ad-matrix] [viprasol/ad-ladder]
- Native look: selfie framing, hard jump cuts, remove breaths in the hook, keep natural feel in body; correct colour only (≤0.4); white text black outline, no cinematic grade, no letterbox, no studio polish or logo stings. [viprasol/ugc-ad-matrix] [viprasol/ugc-ad-kit] [vidmoat/ugc-creator]
- Offer card 2-3 s before end; offer and CTA written on screen even if spoken; product visible at CTA. [viprasol/ugc-ad-matrix] [vidmoat/ugc-creator]
- Ad ladder (campaign cutdowns): 60/30/15/6 s, each rebuilt not trimmed; 6 s bumper = one image, one line, logo (brand visible by 2 s, logo ≥1.5 s); 15 s hook 0-1.5 s, logo+CTA last 3 s; frame-exact durations (30 s = 900 frames at 30 fps); supers held ≥3 s plus 1 s per extra line, ≤15 cps; loudness: social -14 LUFS, US TV -24 LKFS, EU TV -23 LUFS. [viprasol/ad-ladder]
- Ethics/compliance (several skills agree): real customer or disclosed paid creator; no fake/AI testimonials (FTC 2024 rule cited); no invented ratings, prices, results; classify every claim (superlative, health, timed result, before/after) and substantiate or remove; disclosure spoken AND shown in first 3 s, not hashtag-only; "Ad/Paid partnership" chip. Design to stricter of TikTok/Reels safe zones; don't cross-post identical creative unchanged. [vidmoat/ugc-creator] [viprasol/ugc-ad-matrix] [vidmoat/ad-promo]
- Common ad mistakes: all hooks same angle; logo first; text under the CTA button; fake customer voices; offer not on screen; body edited differently per variant (ruins test). [viprasol/ugc-ad-matrix]
- Music: licence-safe or platform library only (for Spark); ~120 BPM or above energetic bed. [vidmoat/ugc-creator] [viprasol/ugc-ad-matrix]

---
### 11. FAILURE MODES (collected)

1. Slow open, greeting, logo first, fade-up from black. [viprasol] [iart]
2. Hook never paid off / answers its own question / hook describes the video instead of saying something. [viprasol/retention-reel] [yaxeen] [vidmoat/shortform-strategist]
3. Clip starts mid-thought, needs earlier context, ends mid-sentence or into the creator's own end card/menu. [agricidaniel] [viprasol/clip-miner-pro] [lowdevco]
4. Face cropped off / wrong speaker tracked / caption over face or the action. [lowdevco] [viprasol] [kurbaitaev]
5. Text under platform UI (bottom ~20-25%, right rail). [every vertical skill]
6. Over-editing: 3+ stacked overlays, zoom on every cut, SFX on every cut, template look from repeated special animations, ten beats in 30 s. [viprasol] [kurbaitaev] [lowdevco] [aminulzisan]
7. Every pause removed (breathless) or uniform metronomic cuts. [viprasol/retention-reel] [iart]
8. Misheard names/numbers in captions (e.g. "$66"); Whisper word-end drift and hallucinated text over silence (transcribe per speech span). [coleygrantham] [brookejlacey/boring-tools]
9. Leftover filler glued into the next word; clipped word at an edge; cut drops a word silently. Verify by isolated snippet transcription and energy check. [coleygrantham]
10. A/V drift from per-cut rounding; frame truncation off-by-one in HTML-based renderers. [kurbaitaev] [brookejlacey]
11. Black tail flashes at Instagram loop point (plate shorter than voice): hold last frame, check last 0.4 s. [kurbaitaev]
12. Page-load/spinner flashes and accidental context menus in screen demos: cover with a still. [coleygrantham]
13. Invented claims, prices, counts, quotes (Frankenbite splices), fake testimonials. [vidmoat] [viprasol] [lowdevco] [brookejlacey]
14. Letterboxed 16:9 or tiny blurred-pad picture. [vidmoat/reframing] [lowdevco]
15. Test ads edited differently per variant. [viprasol/ugc-ad-matrix]
16. Stale evidence: after changing the mix, re-transcribe; QA on the final render not an earlier one. [coleygrantham]

---
### 12. WORKFLOW GUARDRAILS THE SKILLS AGREE ON

- Always get user approval on a candidate table before rendering (never auto-render everything). [agricidaniel] [lowdevco] [js-commit-video-editing/shorts] [kurbaitaev]
- Look at frames (hook, mid, last, loop seam) before encoding; render low-res preview/animatic first. [iart-tiktok] [lowdevco] [nateherk] [kurbaitaev]
- Don't modify originals; work in separate folders; report measured numbers (seconds cut, hook chosen, look, file paths). [yerinsabraham] [viprasol] [mg-studio]
- Verify with objective checks: dimensions, frame count, A/V duration, drift, loudness, black frames, silences >0.8 s inside speech, caption safe area, first 1.5 s. [brookejlacey/boring-tools] [kurbaitaev] [viprasol/qc]
- You cannot hear audio: report measured numbers and ask the user to listen. [mg-studio/video-pipeline]
- Fix in source space once, not in six output files (edit-as-text approach: cuts.tsv, rebuild.sh). [brookejlacey/boring-tools]
- At most 3 QA fix rounds, then hand to user. [kurbaitaev] [coleygrantham]

---
