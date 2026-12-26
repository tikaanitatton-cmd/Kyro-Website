# Video Editing Master Playbook

Distilled from 31 open-source agent-skill repositories (MIT / Apache-2.0 licensed text; see SKILL-CATALOG.md). Every rule is tagged `[source/skill]` so you can open the original in `skills/`. Numbers are defaults the source authors give; where sources disagree both values are shown. Treat thresholds as starting values and check them against the creator's own retention data. Nothing here was independently benchmarked.

**How an agent should use this file:** (1) identify the job (long-form, short-form, ad, tutorial, podcast, motion graphics); (2) read the matching Part; (3) follow the section "Workflow order"/"Core model" for sequence; (4) open the named source skill for exact steps; (5) run the QC checklist before delivering; (6) never publish or upload without the human saying so.


---

# PART A. LONG-FORM EDITING (YouTube, podcasts, talks, tutorials, documentary)

### 1. WORKFLOW ORDER (the consensus pipeline)

1. **Intake / ask first.** Get title and thumbnail (the promise the first minute must pay off) [viprasol/longform-retention] [yaxeen/long-form-youtube]; target length, audience, sponsor/paid status, names and spellings, anything that must be cut for legal/privacy reasons [viprasol/podcast-episode] [viprasol/product-review]; what is private on screen [viprasol/tutorial-screen]; only invent numbers the user supplied.
2. **Ingest / triage.**
   - Probe resolution, fps, rotation, duration of every clip; check for variable frame rate and conform once if VFR [roysahar/video-editing] [coleygrantham/edit-longform].
   - Contact-sheet frames (coley: one per 30 s; roysahar: adaptive 3 s for clips <15 s, 5 s <60 s, 15 s <5 min, 30 s beyond) and read them; combine frames with transcript, never frames alone [roysahar/video-editing].
   - Group multiple short takes of the same line as retakes [coleygrantham/edit-longform]; flag duplicates [roysahar/video-editing]; sort footage into project / b-roll library / archive, never delete [js-commit/footage-triage].
   - Screen footage: sweep for secrets (keys, emails, tokens) before editing, then blur in the render rather than only flagging [coleygrantham/edit-longform] [viprasol/tutorial-screen].
   - Multi-camera or separate-mic: sync from audio (clap or waveform correlation), not file timestamps [js-commit/multicam-angles] [ctskool/claude-edit].
3. **Transcript (word-level).** Transcribe once and reuse the sidecar everywhere [js-commit/aroll-draft]. Coley runs two passes (a default one and a literal one that exposes flubs) [coleygrantham/edit-longform]. Whisper end-times run long on drawn-out words, so snap cuts to real silence in the waveform, not to word times [coleygrantham/edit-longform] [js-commit/aroll-draft]. Transcript word times are clip-relative; cut tools take timeline seconds, so convert [vidmoat/talking-head] [vidmoat/dead-air-cleanup].
4. **Story / paper edit, then rough cut.** Pick the hook (strongest "I did X, here is what happened" line), then context, sections, outro [coleygrantham/edit-longform]. For docs/interviews: transcript -> paper edit -> radio edit (audio only, must work with eyes closed) -> cover with picture -> fine cut -> lock -> grade/mix [viprasol/interview-doc] [vidmoat/doc-storyteller]. Tighten A-roll first, lock it, then add b-roll, text, music, SFX, colour in that order [vidmoat/youtube-editor]. Duration-changing edits come before captions and timed overlays [vidmoat/dead-air-cleanup].
5. **Pacing pass** (silences, fillers, retakes, punch-ins, pattern interrupts), see section 2.
6. **B-roll / cutaways / multicam switching**, see section 3.
7. **Audio**: voice cleanup and leveling, then music bed with ducking, SFX, J/L cuts and room tone, see section 4.
8. **Graphics / text / chapters**, see section 5.
9. **Colour**: correct and match cameras first, then a gentle look; accurate colour for UI/product [viprasol/*] [vidmoat/vlog-editor].
10. **Export + QA**: see section 6. Review a half-size/1080p draft first, full-res only after approval [coleygrantham/edit-longform] [js-commit/talking-head-ffmpeg].
11. **Release package**: titles (3-5 options), description with chapters, tags, thumbnail, paste sheet for manual upload; nothing is auto-uploaded [js-commit/youtube-release] [viprasol/chapter-pro]. After about 7 days, read the retention curve and fold patterns back in [coleygrantham/edit-longform] [yaxeen/retention-audit].

---

### 2. HOOK, STRUCTURE, PACING, CUT RULES

#### 2.1 Hook window and opening
- Promise on screen by 0:30, no branded intro (or under 5 s), cold open on payoff/stakes in first 5 s [vidmoat/youtube-editor].
- Stricter variant: specific payoff stated/audible by 0:20; a first visual change inside 5 s [vidmoat/retention-editor].
- Cold open 0:00-0:15, stakes/rules/prove-the-thumbnail 0:15-1:00; no channel intro or subscribe ask in minute one [viprasol/longform-retention].
- Hook section 0:00-0:30, setup 0:30-1:30; hook max 30 s and outro max 15 s at any runtime [yaxeen/long-form-youtube].
- Coley's own channel data: viewers lost about half in the first 30-45 s; result or stakes in the first 10 s, a concrete reason to keep watching by 30 s, and strongest footage in the first 2-3 minutes [coleygrantham/edit-longform]. "Coming up" card with 2-3 preview frames in the first 30 s; promise and structure on screen by ~35 s [coleygrantham/edit-longform].
- First line/frame must confirm the title/thumbnail promise; mismatch is the usual cause of a 0:30 cliff [yaxeen/long-form-youtube] [yaxeen/retention-audit]. Healthy: at least 65-70% still watching at 0:30 [yaxeen/retention-audit].
- Video essay: cold open 10-30 s, thesis by 60 s [vidmoat/video-essayist]; cold open 0-5% of runtime, thesis 5-10% [viprasol/video-essay].
- Vlog: goal stated in first 60 s and resolved before the end; cold open on best moment 5-15 s [vidmoat/vlog-editor] [viprasol/vlog].
- Never open with "hey guys", a logo sting or a greeting [vidmoat/youtube-editor] [js-commit/editing-coach].

#### 2.2 Re-engagement and pattern interrupts (the sources disagree)
| cadence | source |
|---|---|
| Re-engagement beat near 3:00 and 6:00 | [vidmoat/youtube-editor] |
| ~3:00, ~6:00, then every ~3 min, stakes stair-step | [viprasol/longform-retention] |
| Pattern interrupt (recap, new segment with sting+super, format change) every 60-90 s after minute 1; re-reference opening premise every 2-3 min | [vidmoat/retention-editor] |
| Pattern interrupt every 20-40 s (b-roll, angle, on-screen text, tone shift, question) | [yaxeen/long-form-youtube] |
| Sag point at ~40-60% of runtime needs a deliberate re-hook (twist, raised stakes, surprising fact) | [yaxeen/long-form-youtube] [yaxeen/retention-audit] |
| Podcast/video-essay: chapters at topic shifts, every 5-15 min (podcast) | [viprasol/podcast-episode] |
| Lesson: recap or question about every 5 min | [vidmoat/course-editor] |

#### 2.3 Visual-change cadence (the sources disagree)
- At least every 5 s [viprasol/longform-retention]; every 4-5 s for vlog/review [viprasol/vlog] [viprasol/product-review]; every 4-6 s for screen tutorials [viprasol/tutorial-screen]; every 6 s for essays [viprasol/video-essay]; every 8 s for lessons [viprasol/course-module]; every 20 s for talks [viprasol/conference-talk].
- First inside 5 s, then every 10-20 s through minute 1, then no more than 40 s apart; any 40 s stretch with no change is a "cliff" [vidmoat/retention-editor].
- At least every 15 s in talking stretches, shots about 2-6 s [vidmoat/youtube-editor].
- Graphics beats: avoid more than 20-30 s without one early, 30-45 s in the body [nateherk/hyperframes-video-beats].
- Coley motion-heavy house style: about half the runtime is full-screen graphics/screens; face and graphic alternate with median ~6-7 s (90th percentile ~18 s); no face-only stretch over ~20 s [coleygrantham/edit-longform motion-style].
- Counter-warning: the old "1.3 s cut rate" is outdated; measure the creator's own retention instead [vidmoat/youtube-editor]. Do not put a whooshed zoom every 1.5 s through a whole long video [vidmoat/youtube-editor]. Uniform pacing is a failure mode; vary rhythm [vidmoat/pacing] [viprasol/longform-retention].

#### 2.4 Shot-length / ASL ranges
- YouTube talking head + b-roll: median shot 3-6 s, b-roll cutaway 2-4 s; product demo 2.5-5 s; cinematic 4-8 s [vidmoat/pacing].
- Retention-style: ASL 3-6 s (2-5 s in minute one) [viprasol/longform-retention]. Essay 4-8 s [viprasol/video-essay]; key archival moment can play 8-12 s. Podcast 4-12 s, minimum shot 2 s [viprasol/podcast-episode]. Doc interview shots 5-15 s, b-roll 2-5 s [viprasol/interview-doc]. Talk 6-20 s [viprasol/conference-talk]. Lesson 4-10 s [viprasol/course-module]. Review/vlog/tutorial 3-6 / 3-6 / 3-8 s [viprasol/*].
- Essay visuals: new visual every 3-8 s; borrowed clips usually 2-10 s [vidmoat/video-essayist].
- Continuous groove of identical-tempo cuts over 30 s becomes monotonous [batu1/editorial-cut-craft R02].

#### 2.5 Silence, pause and padding thresholds (the sources disagree; pick per genre)
- Coley: pauses over 0.4 s collapse to 0.24 s (cites a 0.2 s long-form standard). Silence of 400 ms+ is a clean cut spot; 150-400 ms only after re-hearing; under 150 ms only if a re-hear proves it. Pads: ~50 ms before and ~80 ms after kept words for plain cuts [coleygrantham/edit-longform]. Detect with `silencedetect` at -40 dB / 0.2 s on cleaned voice.
- Viprasol genre presets for the pause cut: 0.45 s (retention, tutorial, review), 0.4 s (vlog), 0.6 s (essay), 0.9 s (podcast, interview-doc); talks cap gaps at 1.2 s and are not tightened like reels [viprasol/*].
- Nateherk silence agent: only gaps over 0.55 s are trimmed; kept breath is 0.24 s for pauses of 2 s+, 0.20 s after a sentence ender, 0.14 s otherwise; head pad 0.22 s, tail pad 0.34 s; this removes roughly 15-20% of a typical raw take [nateherk/cut-silences].
- js-commit smoother defaults: gap between kept words over 0.6 s always cut; gap holding removed words over 0.4 s cut; cuts under 0.15 s dropped; no clip under 1.0 s; keep at most ~0.25 s before the voice starts and ~0.30 s after, measured on the voice; "tighter" = 0.7x air, "more air" = 1.5x air (heard gap ~0.45 s instead of ~0.3 s). Quiet runs 1.5 s+ inside a keep are review points, never auto-cut [js-commit/aroll-draft].
- Vidmoat: keep 150-300 ms of room around speech (zero padding sounds machine-gunned); 250-400 ms between sentences; preserve 600-900 ms before a punchline, reveal or emotional answer; vary pause lengths; dead air to hunt >0.7 s [vidmoat/dead-air-cleanup] [vidmoat/talking-head] [vidmoat/interview-editor] [vidmoat/podcast-editor].
- Editing-coach: keep a ~0.1-0.3 s breath between sentences [js-commit/editing-coach].
- Silence/pause detection is evidence, not permission to delete; a caption or "podcast look" request does not authorize cutting [vidmoat/talking-head] [vidmoat/dead-air-cleanup].

#### 2.6 Decision rules: what to cut and keep
- Cut: ums/uh, false starts, restarts, mic checks, sentences that restate the previous one, tangents, dead moments, throat-clearing, duplicate sign-offs [coleygrantham] [vidmoat/retention-editor] [viprasol/*].
- Keep: breaths (especially before an emphatic line) [vidmoat/interview-editor]; laughs and reactions that carry emotion [viprasol/longform-retention]; pauses with meaning; deliberate rhetoric/repetition ("I do not post, I do not comment") [coleygrantham/edit-longform] [nateherk/cut-mistakes]; "you know"-type fillers that carry personality in podcasts (`keep-natural`) [viprasol/podcast-episode]; the speaker's natural timing in talks [viprasol/conference-talk].
- Retakes: keep the last (most fluent) good take [js-commit/editing-coach] [viprasol/course-module]; coley says keep the complete one [coleygrantham]. Talks have no retakes to remove [viprasol/conference-talk].
- Automatic mistake detection is review-gated: stutter/false-start/retake candidates are proposed with context and approved by a human, because emphatic repetition looks identical to a stutter; zero cuts is a valid outcome [nateherk/cut-mistakes]. A single "hidden retake" can sit inside one stretched transcript word (a sentence read twice but transcribed once): flag words stretched over 1.2 s with sound in the tail for human audition [js-commit/aroll-draft].
- Never cut mid-word; cut in the gap after a complete thought; never shorten an answer into a claim the speaker did not make; keep the full question when asked [vidmoat/pacing] [vidmoat/talking-head].
- Cut every transcript word from the same decision: dedup check on any 2+ word run repeating within ~12 words [coleygrantham/edit-longform].
- Conflict priority when cuts fight: emotion over story over rhythm (Murch: 51/23/10) [vidmoat/youtube-editor] [batu1/editorial-cut-craft R04].
- Uniform pause-crushing is the "auto-editor tell"; over-tightening turns a conversation into a montage [vidmoat/interview-editor] [vidmoat/podcast-editor].
- Doc ethics (hard constraint): never splice words from different sentences into a statement not made (no Frankenbites), no nod from a different question as agreement, flag any whole-answer reorder, get release forms [viprasol/interview-doc] [vidmoat/doc-storyteller]. Cut or blur audience Q&A voices unless consent exists [viprasol/conference-talk]. Never edit a negative review into a positive; disclose paid/free product [viprasol/product-review].

#### 2.7 Hiding jump cuts (rotate techniques)
- Punch-in amounts: 110-120% alternating with 100% [vidmoat/youtube-editor]; 10-15% (1.10-1.15) [vidmoat/interview-editor]; 15-20% for podcast content cuts [vidmoat/podcast-editor]; 110-130% [js-commit/editing-coach]; coley alternates 1.0 / 1.12; viprasol alternates 1.12/1.07 where stretches exceed 5 s; interview/talk joins covered by a >=1.2x punch-in, other angle, or b-roll [viprasol/interview-doc] [viprasol/conference-talk].
- The same punch-in used twenty times is worse than the jump cuts; rotate with cutaway, 4-6 frame dissolve, other angle [vidmoat/dead-air-cleanup]. Shoot 4K for a 1080p timeline to punch in without softness [js-commit/editing-coach].
- Optional slow push of ~3% on talking head with eased reframing only on contiguous joins [coleygrantham render mode].
- Jump cuts on a presenter are fine in reviews/lessons/vlogs if covered when mid-explanation [viprasol/product-review] [viprasol/course-module].

#### 2.8 J/L cuts
- Lead/lag 0.3-1 s from word timings [vidmoat/j-l-cuts] [viprasol/interview-doc]; 0.5-1.5 s [batu1 R17]; 6-12 frames for podcast [vidmoat/podcast-editor]; vlog 0.5 s for dialogue, up to 2 s into a big sequence [vidmoat/vlog-editor]; doc b-roll enters 8-12 frames before the noun [vidmoat/doc-storyteller].
- In dialogue about two-thirds of cuts can be split; straight cuts on every line = amateur ping-pong [vidmoat/j-l-cuts]. Real source handles are required; do not fake by slipping a linked clip's media start [vidmoat/j-l-cuts]. No join may fall to digital silence; cover with quiet room tone from the same recording [vidmoat/j-l-cuts] [vidmoat/doc-storyteller]. Essay: archival sound up under end of VO line (J) [viprasol/video-essay].

#### 2.9 Multicam / podcast switching
- Master -16 LUFS +/-1 (about -19 if mono), true peak <= -1 dBTP (-2 if ad-run); speaker hold up to 30 s, reaction 2-3 s, wide 5-10 s for crosstalk/laughter; never under 2 s; chapters >=3 each >=10 s; clips 9:16, 30-90 s (max 180 s) [vidmoat/podcast-editor].
- Switch 2-4 frames after the new speaker starts [vidmoat/podcast-editor SKILL]; full brief says new voice leads by 6-12 frames and never cut exactly on onset [vidmoat/podcast-editor craft] (internal tension: lead audio, picture follows).
- Cut to listener only when they really react (not on a timer, never a faked reaction); wide on crosstalk/laughter/topic change; wide reset every 30-60 s or when both talk; don't switch on "yeah"/"mm-hm"; don't cross the 180-degree line [viprasol/podcast-episode] [vidmoat/podcast-editor].
- Two-pass: cameras first, content second; no angle run under 2 s (target 4 s default); trust cut boundaries, whole segments only; hold >=3 s before switching back [js-commit/multicam-angles] [vidmoat/interview-editor].
- Match both cameras' colour/exposure first [viprasol/podcast-episode]. Cold-open teaser: 30-60 s [viprasol/podcast-episode], 30-90 s [vidmoat/podcast-editor].
- Light touch: drop um/uh and long dead air; crosstalk cut only between words; do not reorder what people said except for the teaser [viprasol/podcast-episode]. Level speakers with compress and volume; peak-normalize does not equal loudness-match [vidmoat/interview-editor].

#### 2.10 Specific genres
- **Screen tutorial:** show finished result first (5-10 s), prerequisites, one step = one chapter, recap ~15 s [viprasol/tutorial-screen]. Cut waits/loading/failed attempts only; keep warnings and prerequisites [vidmoat/screen-tutorial]. Never cut the click that matters; keep result on screen >=1 s after each action; zoom 1.6-2.5x on the control, zoom out before cursor travels, 0.4-0.6 s eased moves [viprasol/tutorial-screen]; coley zooms 1.4-1.6 centered on the element and checks whole element stays in frame; identify the real control from visual evidence, not from speech [vidmoat/screen-tutorial]; check source resolution before zooming past 150% [vidmoat/course-editor]. Labels: short verb+object chips; shortcuts as their own chips; blur private data [viprasol/tutorial-screen]. No whoosh on every click; music 28 LU under or none; no colour grade [viprasol/tutorial-screen]. Face-cam inset (PiP) during demos so the speaker never fully disappears [coleygrantham motion-style].
- **Lesson/course:** one objective, 3-10 min (viprasol), <=6 min ideal, ~10 max (vidmoat cites completion ~100% under 6 min, ~50% at 9-12, ~20% past 12); caption max 32 chars x 2 lines (vidmoat) or <=15 cps; 2-3 keywords on screen; hold slide text >=1.5 s per line; -16 LUFS within 1 LU across lessons; recap card each lesson; same template every module; deliver MP4 + VTT + transcript [vidmoat/course-editor] [viprasol/course-module].
- **Talk/keynote:** title card 3-5 s; cut to slide when speaker says "as you can see" or reads a number, hold slide 4-6 s+; trim applause to 1-2 s; keep Q&A best 1-3 questions; highlight 60-90 s; music only on title/end card [viprasol/conference-talk].
- **Video essay:** narration 140-160 wpm (110-130 dense; ~170 max); runtime = words / pace + 10-20%; visuals within half a second of their key word (land 0.1 s before the words per viprasol); quote hold = words/3 + 1 s; chapters 3-6; music >= 8 dB under voice; show-then-explain; every borrowed clip credited on screen and annotated; fair use is case by case [vidmoat/video-essayist] [viprasol/video-essay].
- **Documentary/interview:** radio edit first; reserve 2-3 spots of 5-10 s where nobody talks; every interview cut covered by b-roll overlapping 0.5-1 s each side, a second angle, or a >=1.2x punch-in; cutaway >=1.5 s, nod ~2 s; breathe 1-3 s after emotional lines; lower third on first appearance only, held 3-5 s (0.6 s + 0.25 s per word, min 3 s); 5-7 selects for a short; archive stills Ken Burns ~1-3% scale per second [viprasol/interview-doc] [vidmoat/doc-storyteller].
- **Vlog:** cold open, hint, setup, activity, wrap-up; 8-12 min daily vlog; b-roll shots 3-5 s, montage shots 1-2 s, no montage over ~30 s without a story beat; location established in 1-3 shots; natural-sound breaks 1-3 s; slow motion only from 50 fps+ sources; montage 80% of cuts within 2 frames of a beat; top-and-tail every clip; no long sign-off [vidmoat/vlog-editor] [viprasol/vlog].
- **Product review:** verdict tease first (0-5%), disclosure by ~5-13%, 3-6 key specs, b-roll over at least half of talking, price with a date, pros/cons separate, product colour true [viprasol/product-review].
- **Long-form script structure:** 3-6 chapters, each a mini three-act and named as a curiosity gap; open-loop chain (never close a loop without opening another); sag re-hook; one CTA, outro <=15 s [yaxeen/long-form-youtube]. Spatial open loops: plant in hook, re-show at every section boundary (~2 s), advance visibly, close on the opening image [nateherk/video-storytelling].

---

### 3. B-ROLL RULES
- B-roll follows the words: start on the word it illustrates or a few frames before; hold the face for emotion and claims [vidmoat/youtube-editor] [js-commit/editing-coach].
- A brick must show exactly what the words describe (same product/device/action); if nothing fits, place nothing and log a shoot-list "need". A wrong brick is worse than a gap [js-commit/broll-brick-layer] [js-commit/talking-head-ffmpeg].
- Brick length 3-15 s cut inside one scene on calm motion; each source range used once; do not butt two ranges of a locked-off shot; any stretch over 15 s with no b-roll needs a brick, a need, or a stated reason [js-commit/broll-brick-layer]. Typical b-roll 2-6 s; flashes under ~1 s read as flicker; any visible shot under 0.6 s is a flash (about 13 frames reads as a flash, 16 does not) [js-commit/editing-coach] [js-commit/broll-brick-layer].
- Open on the speaker: no brick in the first 3 s; leave demos/hold-to-camera moments uncovered; brick opens and closes inside the action (skip the set-up/walk-in frames); brick edges sit on jump cuts (0.1-0.6 s off an edge leaves a flash of face); 15-35% coverage is normal for a review with demos [js-commit/talking-head-ffmpeg].
- Review/vlog: b-roll over at least half of the talking; essay ~every 3-8 s; verify frames in each source range before placing, names/notes are only leads [js-commit/broll-brick-layer].
- B-roll with its own sound gets a low ambient under it; stock b-roll must be free for monetized use, no account wall, credit noted [js-commit/editing-coach] [js-commit/broll-brick-layer stock-sources]. Check screenshots/recordings for private details first [js-commit/talking-head-ffmpeg].
- Do not decorate: illustrate the noun, avoid literally illustrating every noun in docs [vidmoat/doc-storyteller] [viprasol/interview-doc].
- Framed/real-UI treatment (Coley house style): real UI inside a floating rounded frame with soft shadow on a non-flat dark backdrop, slow 3-5% push, punch-in to the discussed detail, context-tag pill top-left, never full-bleed raw [coleygrantham motion-style].

---

### 4. AUDIO
- **Loudness:** YouTube master -14 LUFS integrated, true peak <= -1 dBTP (viprasol/vidmoat/js-commit/ctskool/coley all agree; js-commit and vidmoat/interview-editor use -1.5 dBTP; coley final -14 / -1 dBTP with voice stems at -14.0 LUFS, -1.5 dB peak). YouTube turns loud uploads down but does not turn quiet ones up [js-commit/youtube-release] [vidmoat/youtube-editor]. Podcast audio feed -16 LUFS (-1 dBTP), video episode -14 [viprasol/podcast-episode] [vidmoat/podcast-editor]. Course/LMS -16 LUFS, within 1 LU across lessons [vidmoat/course-editor]. Measure the exact file to be uploaded; two-pass ffmpeg loudnorm fix [js-commit/youtube-release]. Peak-normalize is not loudness; never claim a loudness target from a peak normalise [vidmoat/talking-head].
- **Recording/levels:** peaks about -12 to -6 dBFS; dialogue sits about -20 to -10 dBFS in mix with peaks under about -6; record 10-20 s room tone per shoot; high-pass ~80 Hz for rumble; heavy denoise sounds watery; Resolve Voice Isolation 50-70% not 100% (Studio only) [js-commit/editing-coach audio].
- **Music under speech (sources disagree):** ~20 dB under voice (coley: -27 to -26 LUFS under talking head, ducked via sidechain ~21 dB in speech, ~-27 dB in gaps); 15-25 dB lower [js-commit/editing-coach]; "LU" values 18-24 (retention), 24-28 (essay), 26-30 (doc), 28 (tutorial) [viprasol/*]; at least 8 dB [vidmoat/video-essayist]; routine 5-8 dB duck [batu1 R18]. Music on intro/outro/title cards only for podcast, talk, lesson (-30 to -32 dB bed) [viprasol/podcast-episode] [viprasol/conference-talk] [viprasol/course-module]. Change music at section boundaries, never mid-sentence [vidmoat/youtube-editor].
- **SFX:** 3-6 per minute for high-retention (whoosh on moves, ding on counts, riser into reveals, 0.5 s silence before payoff) [viprasol/longform-retention]; none in conversations/talks/docs; soft clicks only on key UI clicks. Coley (motion-graphics style) pops 0.3 / whoosh 0.38 / impact 0.5 gain, SFX hit frame-aligned within ~7 ms; music/SFX must be non-copyright (generated) [coleygrantham/edit-longform].
- **Cut audio hygiene:** 30 ms equal-power fades at real cuts [coleygrantham]; 10-30 ms anti-click fades [batu1]; 2-frame centered crossfade at dialogue cuts [forward-future/smooth-davinci-audio-cuts]; no digital silence at cuts; room tone under cuts [viprasol/podcast-episode] [vidmoat/j-l-cuts].
- Level each speaker independently (match anchor); de-ess, light denoise; broadcast EQ [viprasol/podcast-episode] [forward-future/edit-davinci-interview]. Keep unprocessed copy; avoid pumping/metallic artifacts [forward-future/clean-davinci-dialogue].
- **Lip sync:** webcam lags mic about 100 ms and denoise adds ~25 ms; measure and correct per section; aim within a frame [coleygrantham/edit-longform].

---

### 5. GRAPHICS, CAPTIONS, CHAPTERS
- Chapters: first at 00:00, at least 3, each at least 10 s, else YouTube silently disables them [vidmoat/youtube-editor] [vidmoat/podcast-editor]; 4-10 chapter cards (2.5 s each) and lower third at ~3 s [viprasol/chapter-pro]; name chapters as hooks/curiosity gaps [yaxeen/long-form-youtube] [viprasol/longform-retention]. Every topic change needs an audible and visual marker (sting + super) [vidmoat/retention-editor].
- Captions: long-form generally sidecar SRT/VTT, not burned in; coley says no burned captions on a long-form [coleygrantham]; sentence-case, 2 lines, <=15-17 cps for accessible subs [viprasol/*]. Burned captions belong on Shorts clips [viprasol/vlog].
- Readable floors (Coley, provisional): ~3 s for anything read, 5-7 s for a card, 8+ s for diagram/table; graphics under 1.5 s are flagged (accents 0.5 s); leave 0.35 / 0.25 s clearances at transitions; hold >=1 s of picture after the last word before the closing fade [coleygrantham/edit-longform]. Keep any card up for the whole topic span, not a 5-8 s flash over a 20-40 s topic; start a beat 0.2-0.6 s before the anchor word [nateherk/hyperframes-video-beats]. Paper full-screen beats 4-12 s; glass lower-thirds in lower half, never over the face [nateherk/hyperframes-video-beats].
- Graphic discipline: "one idea, one graphic, held long enough to read" [coleygrantham taste]; no graphic per sentence; if it does not get a word it does not get drawn; ~20 on-screen words per section; one element at full brightness with context dimmed; five colours with fixed meanings [nateherk/video-storytelling]. Persistent-world camera moves (not a new scene every few seconds) to keep orientation [nateherk/video-storytelling].
- Name cards/lower thirds: at first appearance only, exact spelling from the user [viprasol/podcast-episode] [vidmoat/doc-storyteller].
- Counters/timers/stakes on screen for challenge videos [viprasol/longform-retention]; count-ups ~1 s, blur+fade entrances 0.4-0.5 s, no bouncy pops [coleygrantham motion-style].
- Colour: unify cameras, then a gentle look ("portra"/"cool-corporate" 0.5 for podcasts, "documentary-natural"/"fuji-eterna" 0.5 for docs/essays, "punchy" 0.6-0.7 for entertainment, none for UI/tutorials/lessons) [viprasol/*]; subtractive hierarchy: 1-2 accent hues [batu1 R11]. Slow motion only from >=50 fps [vidmoat/vlog-editor].
- End: delete everything after the payoff except 5-20 s of end-screen space; no "thanks for watching"/recap over it; end within 1-2 s of the payoff in retention format [viprasol/longform-retention] [vidmoat/youtube-editor]. Title <= ~60 chars, front-load the hook word (~first 40 chars show on mobile), one idea, 5-10 variants across at least 4 formulas; thumbnail one focal point, <=4 words, text must not repeat title [yaxeen/titles-and-thumbnails].

---

### 6. EXPORT SPECS AND QA
- Master 16:9 1920x1080 (viprasol) or 3840x2160 for long-form finals (coley 4K60 HEVC cq17 then AAC 320k; ctskool 3840x2160 30 fps); 16:9 at source fps [vidmoat/youtube-editor]; H.264/H.265 MP4, match timeline fps (never convert at render); YouTube recommended SDR H.264 bitrate: ~8 Mbps 1080p 24-30 fps, ~12 Mbps 48-60 fps, 35-45 Mbps 4K 24-30 fps [js-commit/editing-coach resolve-tour]. 48 kHz AAC [vidmoat/youtube-editor sources]. Set timeline fps/resolution before editing; fractional frame rates matter [js-commit/editing-coach] [forward-future/render-davinci-video]. Course: >=1280x720, stereo audible in both channels [vidmoat/course-editor]. Teaser for Shorts: separate 9:16 recut with face-aware reframe, not a hand-set scale [vidmoat/youtube-editor].
- Draft QC checklist assembled from sources: promise on screen by 0:30; no talking span >15 s (strict) / >40 s (loose) without a visual change; new beat by 3:00; valid chapters; last 5-20 s end-screen ready; -14 +/-1 LUFS; frame count / black frames / loudness / true peak / silences checked by tool; contact sheet of opening, every seam, closing; listen across each join; no word cut; no clicks at cuts; text readable (9:16 safe zone 10%-85% height) [vidmoat/youtube-editor] [js-commit/talking-head-ffmpeg] [viprasol/chapter-pro] [coleygrantham].
- Coley's six frame checks: animation plays twice, graphic flashes for a split second, text lands too late, graphic on face, a word said twice in a row, lip drift [coleygrantham/edit-longform]. Brief near-white flashes and holds under the readable floor are auto-flagged; classify each as real vs false positive before fixing [coleygrantham render mode].
- Hand-off hygiene: version every output (never overwrite a final), back up before scripted changes, render finals only after approval, publishing/upload is a separate human step [js-commit/*] [ctskool/claude-edit].
- Review loops: apply review notes additive first (b-roll, cards, text) then structural (cuts shift timestamps); note timestamps are usually late, so anchor to the sentence that just ended [js-commit/edit-review-notes].

---

### 7. COMMON FAILURE MODES (merged)
Channel intro or greeting before the hook; opening not matching thumbnail; promise paid off at minute 8; signalling the end early / outro after payoff; uniform pacing; same punch-in on every jump cut; cutting every breath or pause; cutting on every "yeah" in multicam; one speaker louder; digital silence at cuts; clipped words from Whisper end-times; music wall-to-wall or louder than voice; b-roll that decorates or shows the wrong product; unattributed quotes/clips; 4K UI shown full-frame unreadable; leaked secrets on screen; cutting the click that matters; Frankenbites; spec dumps read off a sheet; prices without date; missing disclosure; graphic per sentence; graphics on the face; unlabeled steps; 25-minute lessons; mismatched module looks; invalid chapter lists [consolidated from the tagged sources above].

---


---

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

---

# PART C. TECHNICAL CRAFT (audio, colour, captions, cuts, FFmpeg, export, QC, hand-off)

### 1. AUDIO

#### 1.1 Order of operations and diagnosis
- Diagnose first. Noise, level and balance have different fixes, and applying all three blindly makes things worse. [vidmoat/audio-cleanup]
- Match the control to the problem [vidmoat/audio-cleanup]:
  - Hiss, fans and AC need noise reduction (0-100).
  - Rumble, thumps and traffic need a low-cut. In Vidmoat, "denoise" is only a high-pass up to about 470 Hz and does nothing for hiss.
  - Mains buzz needs a hum notch at 50 or 60 Hz, matching the local supply.
  - Harsh S sounds need a de-esser.
  - A gate is a light downward expander. Too much makes the background pump between words. It is not a room-tone tool.
  - Over-reducing noise makes voices sound "underwater", which is worse than hiss.
- The Vidmoat doc says one measured test took hiss down 17 dB and a mains tone down 33 dB. [vidmoat/audio-cleanup]
- Dialogue chain order is fixed [viprasol/video-studio-core audio.md; viprasol/finishing-pro]:
  1. high-pass
  2. de-hum
  3. de-click
  4. de-noise
  5. EQ
  6. de-ess
  7. gate
  8. compressor
  9. soft limiter
- Dereverb comes before denoise, and each is done once, losslessly, on the voice alone [mg/video-audio]:
  1. WPE dereverb
  2. DeepFilterNet3 denoise, with strength chosen from measured SNR
  3. 70 Hz high-pass
  4. Output as a 48 kHz, 24-bit mono WAV, sample-aligned with the picture
- A second "polish" pass does the following and never denoises again [mg/video-audio]:
  - 80 Hz high-pass
  - gentle EQ
  - de-ess
  - 2.5:1 compression
  - SFX untouched, music ducked
  - loudness to target
  - true-peak limiter
  - fade the tail
  - one AAC encode
- Stacking denoisers, spectral subtraction and gates is what makes voices robotic. Rule: one denoiser, one dereverb, no gates, never raise loudness above the delivery target. [mg/video-audio references/tuning.md]
- Symptom table [mg/video-audio tuning.md]:
  - Hiss remains: stronger denoise.
  - Watery or underwater: lighter denoise.
  - Echo remains: stronger dereverb. Severe echo cannot be fully removed, so say so.
  - Thin or boxy: lighter dereverb.
  - Harsh S: "warm" tone.
  - Muffled: "clear" tone or a lighter denoise.
  - Music fights the voice: lower the music, e.g. -24 dB.
  - Compare loudness-matched excerpts, because louder always sounds better.
- A model dereverb or denoise (Desert Ant "Clear", a DeepFilterNet3 variant) is the real fix for room reverb. No EQ or compression removes reverb. Run it only when the user asks, at strength 1.0 (partial blends bring the reverb back), on speech only, never on a finished mix with music. Do not run it together with Resolve's Voice Isolation. [js-commit/voice-clear]
- Resolve Fairlight dialogue [ff-davinci/clean-davinci-dialogue]:
  - Keep an unprocessed copy.
  - Build a reusable editable voice chain: NR, expansion, EQ, compression, limiting.
  - Tune by ear to the speaker.
  - Keep breaths and consonants.
  - Check loudness and peaks, and watch for pumping or metallic artifacts.
  - If a continuous processed file is needed, render at the source sample rate and measure alignment.

#### 1.2 Voice EQ and dynamics numbers
- Vidmoat sound-designer voice chain [vidmoat/sound-designer]:
  - high-pass at 80 Hz
  - cut mud at 200-400 Hz
  - presence lift at 3-5 kHz
  - de-ess at 5-8 kHz with 3-6 dB of reduction MAX
  - no stereo-widening of the voice
- Viprasol high-pass is 80 Hz for male and 110 Hz for female voices, and 120-150 Hz for lav rumble. [viprasol/video-studio-core audio.md]
- Viprasol denoise levels [viprasol/video-studio-core audio.md]:
  - "light" is afftdn nr 10 / nf -50 (default).
  - "true" is 12 / -45.
  - "strong" is 20 / -40.
  - rnnoise is an optional model.
  - Dehum notches sit at f, 2f, 3f and 4f.
  - Declick is adeclick t=4.
  - A gate lowers gaps by about 12 dB and never fully mutes.
  - Compressor is 3:1 with 10/120 ms timing and a threshold of about -20 dBFS.
  - EQ presets: clear (mud cut, +2.5 dB presence), warm, broadcast (-3 dB mud, +3 dB presence), phone (300-3400 Hz) and radio (200-5000 Hz).
- Per-speaker handling: treat each interview speaker independently for noise and loudness. [ff-davinci/edit-davinci-interview]

#### 1.3 Loudness targets
- Default delivery in Vidmoat is -14 LUFS integrated and **-1.5 dBTP** true peak. Podcast is -16. EBU R128 is -23 LUFS with -1 dBTP. Netflix is -27 LKFS dialogue-gated with -2 dBTP. [vidmoat/sound-designer; vidmoat/audio-cleanup]
- vidmoat/audio-ducking and viprasol use **-1 dBTP** for web, podcast and EBU, with YouTube and streaming at -14. [vidmoat/audio-ducking; viprasol/video-studio-core]
- Viprasol target table [viprasol/video-studio-core audio.md]:

  | Target | LUFS | dBTP | LRA |
  |---|---|---|---|
  | YouTube / Facebook | -14 | -1 | 11 |
  | TikTok / Reels / Shorts | -14 | -1 | 7 |
  | Spotify | -14 | -1 | 9 |
  | Podcast / Apple | -16 (mono podcasts -19) | -1 | 8 |
  | EBU | -23 (±0.5) | -1 | 15 |
  | ATSC A/85 | -24 | -2 | 15 |
  | Netflix | -27 | -2 | 18 |
  | Cinema | -27 | -2 | 20 |

  - YouTube's -14 is labelled "observed, not published".
  - YouTube only turns loud uploads down.
  - The mix graph limits at TP minus 0.5 dB for AAC.
- Pass/fail tolerance is ±1 LU of target [viprasol/finishing-pro; viprasol qc-checklist]. vidmoat/audio-ducking wants within 0.5 LU. The deliver.py presets aim to land within 0.3 LU. [viprasol delivery.md]
- Home-video montage master is -16 LUFS, with music cues at -20 LUFS and the clips' own sound at about -21 dB RMS. [js-commit/montage-music]
- Normalise by loudness, never by peak:
  - "normalize" in Vidmoat is peak normalisation. One cough sets the gain and two clips can differ by 15 dB. [vidmoat/audio-cleanup; vidmoat/audio-ducking]
  - Never quote a LUFS figure for a mix you did not measure. Source-window readings are mono, before gain and effects. [vidmoat/audio-cleanup; vidmoat/sound-designer]
- Mix to the target and do not lean on the limiter. [vidmoat/audio-ducking]
- Dynamic mode of a single-pass loudnorm pumps and outputs 192 kHz. Use two passes with linear=true and set -ar 48000. [vidmoat/audio-ducking]
- If pass 2 reports "Dynamic", the target was unreachable within the true-peak ceiling. Lower the peaks and rerun both passes. [vidmoat/audio-ducking ffmpeg-recipes]

#### 1.4 Music under speech and ducking
- Music sits **12-18 dB below the voice**. Under 12 it competes, and past 18 it vanishes. [vidmoat/audio-ducking]
- Duck depth is **10 dB (range 6-12)**. Deeper reads as the music switching off. [vidmoat/audio-ducking]
- Automation timing from speech timings [vidmoat/audio-ducking]:
  - Ramp down over 150 ms, ending at the first syllable.
  - Hold 200 ms after the last word.
  - Ramp up over 500 ms.
  - Stay ducked through any pause shorter than the whole envelope (about 0.85 s).
  - Releasing between phrases is the "pumping" that sounds amateur.
- Sidechain fallback [vidmoat/audio-ducking]:
  - ratio 4
  - threshold about 13 dB under the voice's typical peak (a linear value in ffmpeg, e.g. 0.067 for -23.5 dB)
  - attack 30-80 ms
  - release 250-700 ms
  - Depth is roughly (voice level - threshold) × (1 - 1/ratio).
  - In one measurement a -30 dB threshold at ratio 8 ducked 17 dB (too deep). A -23.5 dB threshold at ratio 4 ducked 9 dB.
  - The compressor reacts after the first syllable, which is why timed automation is the default.
- Other duck figures:
  - 6-12 dB with 0.25-0.7 s ramps [vidmoat/sound-designer].
  - Music bed 0.35 and duck-to 0.2 is only about 5 dB. For 10 dB use duckTo = bed × 10^(-dB/20), about 0.11 [vidmoat/music-bed].
  - Routine duck of -5 to -8 dB under VO [batu R18].
  - Viprasol `duck: true` is about 10 dB, with a 20 ms attack and 700 ms release. "speech-aware" is a 6 dB compressor plus a 4 dB dip per phrase, ramping 200 ms down and 500 ms up. Music-forward montage uses depth 5. [viprasol audio.md]
  - About 6 dB, never shorter than about 1.2 s, and only under a spoken line worth hearing [js-commit/montage-music].
- Bed level under dialogue is **18-24 LU under** (`under: 20`) [viprasol audio.md; viprasol/finishing-pro]. mg defaults to music_db -20, ducked further. [mg/video-audio]
- A sung track under speech: do not duck deeper, because it pumps. Cut 2-4 dB around 2-4 kHz on the music, or use an instrumental. [vidmoat/audio-ducking]
- Do not duck when the music is the content, such as a music video or a montage cut to a song. Duck only under a spoken intro. [vidmoat/music-bed]
- Music-led edits should skip the dialogue chain (`voice:false`). [viprasol/finishing-pro]
- Every music track fades out rather than stopping dead. A loop uses whole bars and no fade at the seam. [vidmoat/music-bed]
- Music-fit tools cut music to length on bar lines, with 60 ms equal-power crossfades and a 4-bar-phrase-aware join. `endButton` puts a hit on the last downbeat 0.6 s before the end. [viprasol audio.md]
- Natural endings: choose in-point so the song's real ending lands on the last shot, rather than fading a song that is still going. [js-commit/montage-music reference/craft.md]
- Cue transitions [js-commit/montage-music craft.md]:
  - Outgoing cue fades about 1.2 s, with a 0.3 s overlap.
  - Smash cut: fade-out 0.25 s, once per video.
  - Adjacent cues sit within about 3 LU unless it is a deliberate smash cut.
  - Wind or chatter are lowered about 6 dB, not muted. Silence under music sounds fake.
- Licensing [vidmoat/music-bed, vidmoat/media-sourcing; viprasol audio.md; js-commit/montage-music]:
  - Vidmoat: only CC0 stock and Lyria generation are commercially safe.
  - Viprasol lists YouTube Audio Library, Pixabay and Incompetech (CC BY, credit). Avoid NC licences.
  - Content ID claims commercial songs even on unlisted uploads.
  - CC "ND" can count cutting as an edit.

#### 1.5 SFX and silence
- One SFX per moment. A riser leads into the cut, a whoosh starts about 0.1 s before so its peak lands on it, an impact lands ON the cut, and a pop lands as a graphic appears. Hits go on graphics and major transitions, not every cut. Level starts around 0.3-0.5, under the voice. [vidmoat/music-bed]
- Viprasol placement [viprasol audio.md]:
  - A 0.6 s whoosh starts about 0.4 s before the cut, since it peaks at about 65% of its length.
  - Risers start 1.2 s before the hit. A long riser starts 4 s before, and a reverse cymbal 2 s before.
  - Gains: UI 0.3-0.5, whoosh 0.4-0.6, impacts 0.4-0.7. No more than two sounds at once. Leave most of the video dry.
- Silence is a tool [vidmoat/sound-designer, vidmoat/music-bed, viprasol audio.md, batu R13]:
  - Before a hit, drop everything to near-silence for 0.5-1 s. Viprasol says 0.5-2 s, and batu says a 0.4-0.6 s vacuum (range 0.3-0.8).
  - Keep room tone under it, with 10-30 ms anti-click fades at the edges.
- Pre-lap: the next scene's sound under the tail of this one makes a hard cut feel inevitable. [vidmoat/sound-designer]
- Layer priority is dialogue, then music, then effects, then ambience. A production gets a sound layer by default, but a small tweak adds none unasked. [vidmoat/sound-designer; vidmoat/targeted-tweak]
- Solo-SFX audit: mute music and VO and check the first 30 s with SFX only. Four roles: risers, whooshes, impacts, clicks/foley. [batu R12]
- Reverb-tail routing: put the music tail on a separate overlapping reverb track extending 1.5-3.0 s past the cut. Clip-level tails truncate in FFmpeg concat or Remotion sequences. [batu R15; batu tool-adapters]
- Rhythmic micro-timing: in rapid click montages a 1-frame shortfall is audible. Keep pulse spacing even, and roll off highs about 4-8 kHz. [batu R14]

#### 1.6 Splices, seams and room tone
- No splice at digital silence. Cover open gaps with a measured quiet stretch of the same recording. Never report room tone you did not place and listen to. [vidmoat/sound-designer; vidmoat/audio-cleanup]
- Seam fades:
  - 10-12 ms minimum join fade; 20-40 ms crossfades for documentary or interview with differing room tone [viprasol craft.md].
  - Unboxing clips use 10 ms [js-commit/unboxing-cut]. batu uses 10-30 ms anti-click fades.
  - Resolve: centered **two-frame** audio crossfades at dialogue cuts, with no video transitions. Check for clipped speech, clicks, doubled syllables and exposed gaps. [ff-davinci/smooth-davinci-audio-cuts]
- Dialogue cut points [viprasol craft.md]:
  - Cut at energy valleys, never inside a word.
  - Keep 0.10-0.15 s before a word (the breath) and 0.05-0.08 s after (decay).
  - Do not remove every pause.
- Speech-mute for narration over sound-led takes: silence each word padded by 80 ms, bridge gaps under 0.25 s, and fill with the beat's own room tone. [js-commit/unboxing-cut]
- Sync external or dual-system audio by sound sync (an offset), and level-match cleaned and original ranges. [vidmoat/editing-glossary; js-commit/voice-clear]

#### 1.7 Listening limits
- You cannot hear the result. Report measured numbers and ask the user to listen. [mg/video-audio]
- Verify by measuring, then by ear: speech must stay clear at about 30% volume. [vidmoat/audio-ducking; vidmoat/sound-designer]

---

### 2. COLOUR

#### 2.1 Order and process
- Order: balance (white balance, exposure) → match shots → secondaries (qualifier) → look (lift/gamma/gain, LUT or preset) → finishing (vignette, grain). A look applied before balance is why "cinematic" presets look wrong on real footage. [vidmoat/colour-grade; vidmoat/colourist]
- Viprasol order [viprasol/video-studio-core color.md; viprasol/finishing-pro]:
  1. input transform (log to 709)
  2. technical correction (black and white points, WB, exposure, contrast, saturation, then match)
  3. creative look
  4. texture (grain, halation, letterbox and so on, on the finished composite)
  5. legal limiter, last. Clamp only once, at the very end.
  - Grade camera footage only. Captions and graphics keep their colours.
- Shot-match order: white balance → exposure → contrast → saturation → hue. Match to the BEST shot, not the average. [vidmoat/colour-grade; vidmoat/colourist]
- Never grade the vertical cut differently from the 16:9 master. Finish one master and derive the rest. [viprasol/finishing-pro]
- Clipped highlights and crushed blacks cannot be graded back. Say so. [vidmoat/colourist]
- Preserve the existing grade unless a colour change is requested. Use a reference as mood and contrast, not as numbers. [vidmoat/colour-grade]
- Log footage: prefer the official camera LUT over approximate generated transforms. Do not guess the camera. [viprasol color.md]

#### 2.2 Scopes, levels, skin
- Deliver Rec.709, legal range. Blacks at 0 IRE and whites clipped at 100 IRE are lost information. [vidmoat/colourist]
- Skin sits on the vectorscope skin-tone line for any complexion. Complexion changes distance along the line, not angle. Keep skin on the line while chasing teal. Fair-skin keys around 55-70 IRE are craft convention, not a target. [vidmoat/colourist]
- Acceptance check on a render of the graded timeline [vidmoat/colourist]:
  - No new clipped or crushed finding versus the source.
  - Every face shot's faceLuma sits in 0.18-0.88.
  - Preview frames at three points show natural skin.
  - There is no visible camera change across cuts.
- Legal limiter [viprasol color.md, qc-checklist]:
  - Strict Y 16-235 and C 16-240 (default).
  - "EBU" Y 14-241.
  - BRNG under 1% of frames. A FAIL for broadcast, a WARN for web.
  - A js-commit note says a camera's super-white at 255 is clipped to 235 in a Resolve delivery. [js-commit/ffmpeg-to-resolve]
- Auto-correct specifics (viprasol): 12 sampled frames, WB gain clamp 0.7-1.4, a 3% deadband, WB strength × confidence, saturation lifted at most 1.4× or calmed at most 0.8×. The black point never cuts into skin shadows. [viprasol color.md]
- Protect skin with these methods [vidmoat/colour-grade]:
  - Put a colour split in lift (shadows) and gain (highlights), so midtone skin is mostly untouched.
  - Prefer vibrance over saturation when faces already read well.
  - Use a qualifier on the skin range if it still drifts.
  - Never use a global hue shift or a global tint.
  - Colour-pop (isolate one colour) uses a tolerance 0.05-1 (default 0.3). Lower it if faces stay coloured, since skin sits 20-30° from red.
  - Viprasol looks have skin protection built into the LUT, e.g. portra 0.30, kodak-2383 0.25 and ektachrome 0.35.
- Do not crush blacks to 0 or raise global saturation to fix flatness. Avoid pushing saturation to chase "cinematic". [vidmoat/colourist]
- Scale gotcha: in Vidmoat, brightness, contrast and saturation are ABSOLUTE 0-200 with 100 neutral. A writer who treated "brightness 3" as +3 shipped an export that was 11 of 13 frames pure black. [vidmoat/colour-grade; vidmoat/targeted-tweak]

#### 2.3 Named looks, with the numbers
- Teal and orange [vidmoat/colour-grade looks.md; vidmoat/colourist]:
  - lift toward cyan, about [0, 0.02, 0.045]
  - gain warm, about [1.05, 1.0, 0.97]
  - contrast about 110-120, saturation about 105
  - never a global tint
- Film or cinematic: contrast about 112 and saturation about 92. Film reads LESS saturated and MORE contrasted. [vidmoat/colour-grade]
- Matte or faded: lift 0.05-0.08 on all channels (blacks at 5-8%) with contrast about 92. [vidmoat/colour-grade]
- Bleach bypass: more contrast, crushed saturation. [vidmoat/colourist]
- Day for night: temperature -25 to -40, brightness about 70, saturation about 80, contrast about 115. Faces stay readable. [vidmoat/colour-grade]
- Vignette: 0.3 is normal and above 0.45 is heavy. [vidmoat/colour-grade]
- Letterbox: 21:9 or bars of 10-12% height, and only if asked. [vidmoat/colour-grade]
- Grain, halation and chromatic aberration stay low: "felt, not seen". [vidmoat/colour-grade]
- Look strength [viprasol/finishing-pro; viprasol color.md]:
  - Corporate and interviews 0.4-0.6.
  - Social and brand 0.7-0.85.
  - Music videos and trailers up to 1.0.
  - Look names include portra, kodak-2383, cool-corporate, documentary-natural, clean-commercial, teal-orange-pro, food-pop and real-estate-bright.
  - The legacy "teal-orange" is not skin-protected.
- Subtractive hierarchy: pull base saturation slightly down so 1-2 accent hues guide the eye across cuts. Never use CSS `saturate()` on footage. [batu R11]
- Off-white flash: 3 visible frames (about 100 ms), colour #F5F2EB at 80-90% peak, never #FFFFFF. Alternative is a 200-270 ms brand-colour sting. [batu R09]
- AMV and fan edits are the one genre where over-saturation is correct. [vidmoat/beat-sync references/amv-fan-edit.md]
- Adjustment-layer caveat (Vidmoat only): it renders tonal controls only. WB, LUTs, lift/gamma/gain and the qualifier render on clips only. A preset REPLACES the previous look and resets its fields, so apply the preset first and the correction after. [vidmoat/colour-grade]

---

### 3. CAPTIONS, SUBTITLES, ACCESSIBILITY

#### 3.1 Cue and line rules
- Two lines per cue at most. A third line covers the subject and is not read in time. [vidmoat/caption-styling]
- Characters per line [vidmoat/caption-styling; vidmoat/accessibility-lead; viprasol/accessibility-pack; viprasol delivery.md]:
  - 42 on landscape (Netflix/BBC practice).
  - **≤32** for the vertical and accessibility figure in vidmoat/accessibility-lead. Vertical caption fit is about 32 chars at 64 px and 28 at 72 px.
  - Viprasol burn-in on vertical uses 26 chars per line.
- Reading speed [vidmoat/caption-styling; vidmoat/accessibility-lead; viprasol]:
  - Vidmoat: **≤17 cps** (about 160-180 wpm).
  - Viprasol: **≤20 cps** for adults and 17 for kids.
  - WCAG sets no speed limit.
  - Over the limit, split or extend the cue into following silence. NEVER shrink type to fit.
- Cue duration [vidmoat/caption-styling; viprasol]:
  - Vidmoat: **1 s min, 6 s max**.
  - Viprasol: **0.833 s min (5/6 s), 7 s max**.
- Gap between cues: 0, or at least 2 frames. A 1-frame gap reads as a flash. [vidmoat/caption-styling; viprasol]
- Break at clause boundaries: after punctuation, before conjunctions and prepositions. Never split an article from its noun, a first name from a surname, a number from its unit, a pronoun from its verb or an auxiliary from its verb. When two breaks are possible, prefer the one that makes lines closer in length. Bottom-heavy is acceptable. [vidmoat/caption-styling; viprasol delivery.md]
- Speaker changes get a "- " prefix or a name in brackets. Non-speech goes in square brackets, e.g. [door slams] or [tense music]. Do not caption filler that was cut from the audio. [vidmoat/caption-styling; vidmoat/accessibility-lead]
- Never invent caption text. With no transcript there are no captions to make, so say so or transcribe first. [vidmoat/captions; vidmoat/accessibility-lead]
- Captions follow the spoken language, not the chat language. [vidmoat/captions]

#### 3.2 Size, colour and style
- Sentence subtitles [vidmoat/caption-styling]:
  - Landscape: 4.5-5% of frame height (49-54 px at 1080p).
  - Vertical: 64-72 px on 1080×1920.
- Punchy 1-3 word captions: about 140-150 px on 1080×1920, at most about 14 characters per line in mixed case (11 in caps). A one-word caption needs fontSize 196 or more on a 1080-wide portrait canvas in Vidmoat's 1920-reference units. [vidmoat/caption-styling; vidmoat/captions]
- Colour: off-white #F2F2F2 on a 70-80% opaque dark plate, or a 3-5 px dark outline plus soft shadow. A plate guarantees WCAG 4.5:1. Avoid pure white on pure black. [vidmoat/caption-styling; vidmoat/accessibility-lead]
- Fonts: one heavy sans-serif and no more than two families. Thin weights vanish after compression. [vidmoat/caption-styling]
- Karaoke highlight: one accent colour on the active word only, and it must clear 4.5:1. A second "emphasis" colour makes viewers hunt for meaning. Emphasis goes on the key word by meaning, not at random. [vidmoat/caption-styling; vidmoat/captions]
- mg default look: Inter SemiBold 600, sentence case, white with a soft shadow, 2-4 word phrases, size 0.062 of width on portrait. Only keywords take the accent colour, with a pop (scale 1 → 1.12 → 1), and at most one per phrase. Numbers are auto-highlighted. [mg/video-captions]
- Style conflict:
  - vidmoat/editing-glossary names "Hormozi" captions with 3-4 words per line, and vidmoat/captions allows 3-4 for punchy and about 5 for readable.
  - roysahar/video-editing calls word-by-word captions an anti-pattern (distracting) and prefers short phrases on key lines.
  - batu R18 says on-screen copy should punch rather than parrot subtitles, unless accessibility requires verbatim.
- Existing captions are restyled, not re-added. For several cut clips, the first caption call replaces and later calls append. [vidmoat/captions]

#### 3.3 Placement and safe zones
- Vertical 1080×1920 [vidmoat/caption-styling platform-safe-zones.md; vidmoat/reframing vertical-9x16.md]:
  - TikTok keeps clear about 140 top, 400 bottom, 60 left and 180 right (the button rail).
  - Reels keeps clear about 220 top and 420 bottom.
  - For text on both: x 60-900, y 220-1500 (840×1280, not centred).
  - Faces and graphics sit in a centred 900×1400 box. That box is NOT safe for captions at its bottom edge.
  - General vertical rule: out of the bottom 22%, top 11.5-12% and right 17% of width.
  - Vidmoat's checker hard-flags the bottom 20%, top 12%, right 12% and left 6%.
  - Caption y is about +0.2 H (384 px on 1920) from centre. Vidmoat's +0.3 H default sits on the UI edge.
- Landscape and square: title-safe is 90% (5% margins) and action-safe about 93%. A 4:5 feed post uses the landscape rule (54 px sides and 68 px top and bottom on 1080×1350). [vidmoat/caption-styling]
- Viprasol per-platform percentages are in section 7.
- Move captions to the TOP when the lower third has a face, burned-in text, a lower-third graphic or a product. Never put captions over a face, a title card or burned-in text. [vidmoat/caption-styling; vidmoat/captions]
- Overlays [viprasol/video-studio-core]:
  - Enter 0.05-0.1 s before the word.
  - Stay on screen ≥0.6 s.
  - At most 2 at once in reels.
  - Sit inside 10-85% of height and clear of the right 12% in 9:16.
  - Never over the face.

#### 3.4 Timing mechanics
- Transcript times are source-relative. Subtract the clip's source offset and add its timeline start. At 2× speed, durations halve, so re-segment. [vidmoat/caption-styling]
- Reverse, loop, freeze and ramp footage need verified timeline words. [vidmoat/captions]
- A caption on screen while nobody speaks is flagged. Retime it. [vidmoat/captions]
- Sung lyrics are phrase-timed, and ASR under music drops words (one test lost 4 of 17). [vidmoat/caption-styling]
- Cut transcripts against waveform: snap words to measured speech energy and drop words with no speech under them. Never edit word times by hand. [mg/video-transcribe]
- Deliver both a burned-in version for social and a sidecar .srt or .vtt, unless one was asked for. Prefer sidecars for YouTube (searchable, switchable, translatable). [vidmoat/caption-styling; viprasol delivery.md]

#### 3.5 Burn-in with ffmpeg
- ffmpeg's `subtitles` filter measures FontSize and MarginV on a 384×288 grid. FontSize 24 renders as a 90 px font on 1080-line video. Convert with px × 288 / frame_height, or write an ASS file with PlayResX/PlayResY equal to the video size. [vidmoat/caption-styling ffmpeg-burn-in.md]
- ASS facts [vidmoat/caption-styling ffmpeg-burn-in.md]:
  - Plate: BorderStyle=3 takes its colour from OutlineColour. `&H40000000` is black at 75% opacity (colours are AABBGGRR, alpha 00 = opaque).
  - Put the plate on its own layer 0 with invisible text. Put the visible text on layer 1.
  - Inline colour changes on a plate layer draw separate boxes.
  - WrapStyle 2 turns off auto-wrap, and `\N` is the line break.
  - Cap height is about 0.65 × Fontsize.
  - Fit estimate: bold Arial-class mixed case is about 0.44 × font size per character, caps about 0.55 and condensed about 0.35.
  - A 27-character line at 96 px is about 1,140 px wide, which is wider than the frame.
  - On 1080×1920, Alignment 2 with MarginV 420 and MarginL/R 90 holds text inside the safe width. A 68 px style is the reference.
  - Missing fonts fail silently. Check the `fontselect:` log line or pass `fontsdir`.
  - Escape the drive colon in Windows paths.
  - Burn command pattern: `-vf subtitles=file.ass -c:v libx264 -crf 18 -c:a copy`.
  - Format conversions are one command each: `ffmpeg -i in.srt out.vtt`, and `ffmpeg -i in.srt out.ass` as a starting point.
- Viprasol never uses `drawtext`. It uses libass with an ASS file sized to the output, or Pillow PNG overlays. [viprasol delivery.md]
- Hebrew or other RTL: use the `ass` filter with `shaping=complex`. The `subtitles` filter forces simple shaping, which breaks Hebrew. This needs an ffmpeg build with libass. [roysahar/ffmpeg-editing]
- Width estimators lie on condensed faces (one over-estimated by about 3.7×). Judge by rendered frames, not lint. [vidmoat/caption-styling; vidmoat/captions]
- Check tools: `check_captions.py` (vidmoat) and `caption-cps.mjs` (accessibility-lead) flag lines, cps, duration, gaps and overlaps. Both exist in the repo but were not run.

#### 3.6 Accessibility / SDH / audio description
- WCAG 1.2.2 captions (Level A), 1.4.3 contrast at 4.5:1 normal and 3:1 large (≥18 pt or 14 pt bold), and 2.3.1 no more than three flashes per second. [vidmoat/accessibility-lead]
- Viprasol adds 1.2.3/1.2.5 audio description and 1.2.8 a transcript. [viprasol/accessibility-pack]
- SDH [viprasol/accessibility-pack]:
  - Speaker IDs when the speaker is off screen or unclear, e.g. "PRIYA:".
  - Sound tags in brackets for sound that carries meaning, e.g. [applause]. Describe the sound, not an opinion of it.
  - ♪ for lyrics that matter.
  - A tag within 0.7 s of speech merges into the first cue. Leave a gap of 0.8 s or more for a cue of its own.
  - Never use colour alone to identify speakers. [vidmoat/accessibility-lead]
- Audio description [viprasol/accessibility-pack]:
  - Slots are pauses of ≥1.5 s.
  - Present tense, objective, short.
  - Read on-screen text aloud.
  - Do not interpret emotion the face does not clearly show.
  - Place lines only in real pauses, because there is no programme ducking.
  - A freeze extends a slot when needed.
  - Produce a separate "described" version.
  - Have a human review the script.
  - No SCC/CEA-608 output exists, so say so if a broadcaster asks.
- Flag information that is only visual (on-screen text, a chart, a gesture) as needing description in the narration. [vidmoat/accessibility-lead]
- Captions asked for or needed for access win over a "no on-screen text" style rule. [vidmoat/accessibility-lead]
- Localisation and dubbing [viprasol/localise-dub]:
  - Translations run 10-30% longer or shorter.
  - Fit a line by rewriting shorter first, then TTS rate 0.85-1.15 (never above 1.15), then borrowing up to 0.3 s of the following pause, and only then extending the shot.
  - Dub lines start within ±0.1 s of the original.
  - Dub over an M&E bed, or keep the original voice ducked about 18 dB.
  - Label AI voice-over and never claim lip-sync.
  - Have a fluent reviewer check names, numbers and legal or medical claims.
  - Translated on-screen text must be edited too.

---

### 4. CUT, TRANSITION AND PACING RULES

- Cut when information, action, emotion or rhythm changes. Shot length follows content, not a universal interval. [vidmoat/pacing]
- Median shot length [vidmoat/pacing; viprasol craft.md/timeline.md; roysahar/video-editing]:

  | Format | Vidmoat median | Other sources |
  |---|---|---|
  | Short-form | 1.2-2.5 s (first shot under 1.5 s) | viprasol: something changes every 1-3 s, hook within 1.5 s; roysahar: 3-5 s average; batu R01: 0.3-0.7 s state-change shots in demos |
  | YouTube talking head with B-roll | 3-6 s (B-roll cutaway 2-4 s) | viprasol: every 2-5 s in the first minute; interviews 5-15 s with 2-5 s B-roll |
  | Product or explainer | 2.5-5 s | |
  | Cinematic | 4-8 s | |

  Vary the lengths. A cut every 2 s for a minute is exhausting. [vidmoat/pacing]
- Hooks:
  - Open on the most arresting frame, not a title card, logo or fade from black. A hook line is on screen by 0.5 s. [vidmoat/pacing]
  - Hook text of ≤7 words. [viprasol/video-studio-core]
  - Do not lead with a static title card on social. [roysahar/video-editing]
  - The first 2 s must read muted, at 360-420 px wide. [batu R05, Pass 4]
- Cut on motion. Never cut mid-word. Cut in the gap after a complete thought. [vidmoat/pacing; viprasol craft.md]
- Cut on the completed thought, 1-2 frames before a blink (Murch) [viprasol craft.md]. Murch's Rule of Six weights: emotion 51%, story 23%, rhythm 10%, eye-trace 7%, 2D plane 5%, 3D space 4%.
  - Never fix continuity at the cost of emotion or story.
  - A cut scoring below 45 probably lands mid-thought. Move it or hide it.
- Jump cuts: ripple-delete dead ranges of one clip, and hide repeated jumps with a punch-in or cutaway. [vidmoat/pacing]
- 30-degree rule: two shots of the same subject must differ by ≥30° or ≥1.2× size, otherwise it reads as a jump cut. Vidmoat says a full size step. [viprasol timeline.md; vidmoat/camera-motion]
- J/L cuts [vidmoat/editing-glossary; viprasol craft.md and timeline.md; batu R17; js-commit/montage-music]:
  - Inside dialogue use 4-12 frames (0.13-0.4 s).
  - To bring in the next scene's sound early, or let a line land over B-roll, use 0.5-2 s. batu says 0.5-1.5 s. js-commit montage uses about 0.5 s with the clips' own sound low.
  - Avoid "tennis-match" cutting where every line gets its own picture.
  - Reaction L-cuts break up long answers. Skip J/L when comedy timing needs a slam cut.
  - Mechanics: unlink audio and trim the audio edit point alone (Resolve Trim tool, or Ctrl/Cmd+Shift+L for linked selection).
- Match cuts [vidmoat/pacing; viprasol timeline.md; batu R07]:
  - Join shots that share shape, motion or colour, and cut about a third into the movement.
  - If shapes nearly align, a 0.15-0.25 s whip-pan or blur hides the residual.
  - For graphic match cuts, pin the outgoing and incoming shapes to the same screen coordinate and scale. Bridge 33-133 ms (1-4 frames @ 30) with 180° shutter blur.
- Transitions carry meaning [vidmoat/pacing; viprasol timeline.md]:
  - A hard cut is continuous.
  - A dissolve is time passing: about 24 frames in Vidmoat, 12-30 frames in viprasol. Never between every dialogue shot.
  - Dip to black is 0.5-1 s, for section or act breaks. Dip to white is 8-20 frames, for flash or flashback.
  - Whip, zoom or slide is 6-12 frames. Glitch or pixelize is 4-10 frames, for tech or gaming only.
  - Vidmoat beat-sync transitions are 0.15-0.3 s.
  - One style repeated, never a different transition per cut. Use a transition only when a shared vector exists. Default to the hard cut. [vidmoat/beat-sync; batu R06]
  - Resolve/ffmpeg: `xfade` for crossfades, `fade` for dips.
- B-roll: put the cutaway on a later track so it covers the main shot while the audio keeps running. [vidmoat/pacing]
- Viprasol B-roll placement [viprasol timeline.md]: each shot 1.2-4 s, starting 0.1 s before the matching word. Nothing in the first 1.5 s, and at least 0.8 s of speaker between inserts.
- Breathe after a big beat: hold 1-3 s (reaction, wide or silence) after a peak. [viprasol craft.md]
- Climax hold: strip clutter for the biggest proof point, 1.2-3.0 s. Hold ≥ word_count/3.5 + 0.6 s for any on-screen words. [batu R24; batu Pass 4]
- Deadpan: duck or mute music on the turn and hard-cut on the last syllable, with no linger. [batu R03]
- Emotional 1:1 breath hold: keep real-time pauses of about 1.5-4 s when face or breath shifts. [batu R04]
- Hard-cut audio fix: place hits and impacts on or just after the visual event (0-3 frames after is right, early is worse). [js-commit/montage-music]

#### 4.1 Beat grid
- Measure the beat grid. Never invent one. If no beat evidence exists, cut on the action. [vidmoat/beat-sync]
- Emphasis cuts land on downbeats and respect 4, 8 and 16 bar phrases. Cutting on every beat for a minute is a metronome. [vidmoat/beat-sync]
- Frames per beat = (60/BPM) × fps. At 100 BPM and 24 fps that is 14.4, so hand-tapped markers drift. [vidmoat/beat-sync]
- Place cuts 1-2 frames EARLY, because a cut exactly on the transient reads late. [vidmoat/beat-sync]
- Land the last cut on the final beat. [vidmoat/beat-sync]
- batu R02: slip clip in-points so the action impulse lands on the transient ±33-66 ms (1-2 frames @ 30). Avoid more than 30 s of monotonous beat-popping.
- Hold shots 4-8 beats (2-3.5 s at 120 BPM), and save fast cutting for a teaser or peak. Slow songs take longer shots. Payoff on a downbeat. Change shots on the phrase. [js-commit/montage-music reference/craft.md]
- AMV and fan edits: 0.3-1 s shots in hype sections, transitions 0.1-0.25 s on the beat, text of 2-4 words, and end ON the final drop. [vidmoat/beat-sync references/amv-fan-edit.md]
- Beat tooling [viprasol audio.md; js-commit/montage-music]: `interval_cv` ≤0.06 means a steady grid. Otherwise use a uniform grid. A half or double tempo reading does not matter.

#### 4.2 Speed ramps
- A ramp is a curve. A flat speed change is not a ramp. [vidmoat/speed-ramps]
- Vidmoat slow-mo hit: 1.0 → 0.3-0.4 over about 0.3 s with easeOutCubic just before the moment, hold, then back up. Speed is floored at 0.05 in Vidmoat. Motion blur of 50 is about a 180° shutter. [vidmoat/speed-ramps]
- Viprasol [viprasol timeline.md]:
  - Ramp INTO the moment, with a ramp time of 0.3-0.6 s.
  - Hold the slow part 0.5-1.5 s, then snap back.
  - 0.25-0.5× for impact, 1.5-3× for travel.
  - Smooth slow-mo needs high-fps footage. On 30 fps footage, optical-flow interpolation is slow (about 1 min per 4 s of 1080p) and warps on complex motion.
  - Mute or duck ramped dialogue and let music carry the ramp.
- batu R08: ramp UP into cut boundaries and decelerate when words must be read. Build the curve from two bezier halves. Pre-interpolate live-action slow-mo (e.g. RIFE to 119.88 fps); do not rely on low-fps slow-mo.
- Source time is the INTEGRAL of the speed curve. A 1×→3× ramp over 4 s consumes 8 s of source, not 12. Plan handles from the area under the curve. [vidmoat/speed-ramps]
- Make speed changes before captions and timed overlays. [vidmoat/speed-ramps]
- Replays: duplicate, slow the copy to about 0.5 and place it right after. [vidmoat/speed-ramps]

#### 4.3 Camera motion and framing
- One move per shot. Never stack zoom, pan and shake. [vidmoat/camera-motion]
- Punch-in is 1.10-1.15, eased, one per moment. [vidmoat/camera-motion]
- Ken Burns is 3-8% across the hold (about 1-3% per second), alternating direction, with faces kept in frame. [vidmoat/camera-motion]
- Shake goes on hits and drops only (amplitude about 8 for a knock, 30 for an explosion) and decays. [vidmoat/camera-motion]
- Rack focus: blur from high to 0 over about 0.4 s. Whip pan: 0.15-0.3 s. [vidmoat/camera-motion]
- 3D-ish rotation of 3-8° reads as considered. Larger reads as a gimmick. [vidmoat/camera-motion]
- Easing: pick one family per composition. [vidmoat/camera-motion]
- Reframing [vidmoat/reframing; vidmoat/split-screen]:
  - Never letterbox a landscape shot into 9:16, because it fills only about 32% of the frame.
  - Reframe before captions or titles.
  - Follow faces with measured face boxes.
- Split screen / picture in picture:
  - Overlay scale about 0.28 into a corner.
  - Side-by-side clips at about 0.5 scale.
  - Later tracks draw on top.
  - The commentator's voice is on top, with the source ducked.
  - Keep both panes visible. [vidmoat/split-screen]
- Interview layouts: balanced split screen with matched head size and eye line. Multicam: cover each editorial cut with a change to a different physical camera. [ff-davinci/edit-davinci-interview]
- Screen recordings: use native Inspector Zoom and Position, keep crop at 0, and do not replace moving footage with screenshots. [ff-davinci/edit-screen-recording]

---

### 5. STABILIZATION
- Measure the shake first. If a clip is already smooth, leave it, because a second pass costs crop. If it is untrackable (water, fog, darkness, subject fills the frame), leave it. [js-commit/stabilize-clips]
- Parameters [js-commit/stabilize-clips and reference/method.md]:
  - vid.stab, two passes: detect, then transform.
  - Crop budget is 8% by default, with 12% a sane ceiling.
  - Smoothing window is 0.5 s each side.
  - Fixed zoom and never "optimal" zoom, which can pick 50-70% on a wandering handheld shot.
  - Shift is capped so no black edge appears, with a light unsharp mask to offset zoom softening.
  - Detection runs on a copy scaled to ≤1920 wide.
- Quality gate [js-commit/stabilize-clips]:
  - Shake score threshold is 0.8 px/frame at 960 px wide, with a 0.7-1.0 grey zone.
  - The render must cut jitter by ≥15%, otherwise the original is kept.
  - A person must watch the result in motion, side by side. Stills cannot show jitter.
  - If 8% is not enough, use a calmer stretch.
- Never stack stabilizers (phone, camera or Resolve may already have stabilized). [js-commit/stabilize-clips]
- Limits [js-commit/stabilize-clips method.md]:
  - Rolling-shutter jello and baked motion blur cannot be fixed by a rigid shift and rotate.
  - Moving elements in frame (crowds, waves) can fool the estimator.
  - 120/240 fps clips are measured at their recorded rate.
  - If warpy, keep the original and trim to the calmest stretch.
  - Resolve's equivalent is Color page → Tracker → Stabilizer.
  - Gyro cameras are better handled by Gyroflow (a separate free app).
  - Offer it, never install it unasked.
- Prefer `ffmpeg-skill stabilize` or vidstab through `prep.py --stabilize` when the pipeline allows. Plain `deshake` is weaker and unmeasured. [kajisho5-ffmpeg; viprasol/video-studio-core]

---

### 6. FFMPEG COMMAND PATTERNS (generic, from the sources)

Inspect and verify:
- Probe first: `ffprobe -v quiet -show_entries stream=width,height,r_frame_rate,codec_name -show_entries format=duration -of json in.mp4`. Know the codec, resolution, fps, duration and rotation. [roysahar/ffmpeg-editing]
- Check rotation: ffprobe side-data "Display Matrix". Compare one auto-rotated frame with a `-noautorotate` frame by eye before baking rotation. Do not batch-normalise blindly, because some files have wrong metadata. Bake with `-c:v libx264 -crf 18 -c:a copy -metadata:s:v rotate=0`. [roysahar/video-rotation-fix]
- After every op:
  - Confirm the output file is non-empty and has a real duration.
  - Grab a preview frame (`-vf "select=eq(n\,0)"`).
  - Exit code 0 is not proof. ffmpeg can write 0 frames with exit 0 on a bad filter expression. Look for "Nothing was written into output file" in stderr. [roysahar/ffmpeg-editing]
- Disagreement: kajisho5's ffmpeg-skill says "do not probe before or check afterwards" and trusts its self-checking command. Every other source says verify. [kajisho5-ffmpeg vs roysahar/ffmpeg-editing]

Cut, join, speed:
- `-ss` before `-i` is a fast input seek. `-ss` after `-i` is slow and accurate. Re-encode for trimming. `-c copy` can silently drop video when the seek is off a keyframe. [roysahar/ffmpeg-editing; enriquerocha/ffmpeg]
- For filter chains use `trim=...,setpts=PTS-STARTPTS` (and `atrim`/`asetpts`) to reset timestamps. [roysahar/ffmpeg-editing]
- Concat: use the concat FILTER when any editing filters are in the chain. The concat demuxer (`-f concat -safe 0 -i list.txt -c copy`) is only for stream-copy of identical-codec files. [roysahar/ffmpeg-editing; enriquerocha/ffmpeg]
- Speed:
  - `setpts` alone does NOT change duration of constant-fps output. Add the `fps=30` filter, and do not combine with the `-r` output flag. [roysahar/ffmpeg-editing]
  - Enriquerocha's version is the paired filter_complex: `setpts=0.5*PTS` with `atempo=2.0`. atempo is 0.5-2.0 per instance in that source, chained for more. roysahar says 0.5-100 per instance, so the sources disagree.
  - Speed factor = X/Y, setpts multiplier = 1/speed, atempo = speed. [enriquerocha/ffmpeg]
- Scale and pad: `scale=W:-2` keeps aspect ratio with even pixels (required for H.264). Letterbox with `pad`. Crop-to-fill with `force_original_aspect_ratio=increase,crop`. Use `flags=lanczos`. Never squish. [enriquerocha/ffmpeg; roysahar/ffmpeg-editing]
- `drawbox` pitfall: inside it, `w` and `h` mean the box, so use `iw`/`ih` for the frame. The wrong expression can write 0 frames with exit 0. [roysahar/ffmpeg-editing]
- Fades: `fade=t=in:st=0:d=1` and `afade`. Crossfade between clips with `xfade=transition=fade:duration=0.5:offset=...`. [roysahar/ffmpeg-editing; enriquerocha/ffmpeg]
- The Homebrew `ffmpeg` may lack text and subtitle filters. A full build with libass, freetype, harfbuzz, fontconfig and whisper-cpp is needed for `drawtext`, `subtitles` or `ass`. [roysahar/ffmpeg-editing]
- Preview render from a cut list: input-seek each clip, scale to 540×960 with `-preset ultrafast`, and concat. [roysahar/ffmpeg-editing]
- Frame-sheet tools: contact sheet via `fps=...,scale=380:-1,tile=5x1`, to check a muted hook. [batu tool-adapters]

Audio:
- Two-pass loudnorm: pass 1 `loudnorm=I=-14:TP=-1:LRA=11:print_format=json -f null -`. Pass 2 feeds measured_I/TP/LRA/thresh and offset with `linear=true`, then `-ar 48000`. [vidmoat/audio-ducking]
- Mixing: use `amix=...:normalize=0` (ffmpeg 4.4+). Default amix scales inputs down and swells the music when one input ends. [vidmoat/audio-ducking]
- Make mixed inputs share the same sample rate and layout (`aformat`). `sidechaincompress` threshold is linear (0.03 ≈ -30 dBFS, range 0.000976563-1, ratio max 20). `volume=...:eval=frame` changes gain once per frame (about 21 ms at 48 kHz) and is fine for ramps ≥100 ms. [vidmoat/audio-ducking]
- Copy remote inputs to local files first. A long render with http inputs can truncate silently. [vidmoat/audio-ducking]
- Measure: `-af ebur128=peak=true -f null -`. Per-window mean level with `volumedetect`. Gap finder `silencedetect=noise=-45dB:d=0.3`. [vidmoat/audio-ducking; batu tool-adapters used -45dB:d=0.25]
- Anti-click: `afade` of 0.02 s at cut edges. [batu tool-adapters]
- Remotion note: Remotion `playbackRate` must be constant, so pre-process variable speed in ffmpeg. Extreme speeds (>4× or <0.25×) are more reliable in ffmpeg. [enriquerocha/ffmpeg]

GIF and delivery:
- GIF: `fps=8,scale=400:-1:flags=lanczos,split[s0][s1];[s0]palettegen=max_colors=192:stats_mode=diff[p];[s1][p]paletteuse=dither=bayer:bayer_scale=4`. fps 8-12 is plenty. Smallest: fps 6, 320 px, 128 colours, bayer_scale 5. Quality: fps 10, 600 px, 256 colours, bayer_scale 3. Target under 5 MB for GitHub embeds (hard limit 10 MB) and under 1 MB for chat. Do not use GIF for audio, clips over 15 s or high-detail footage. [roysahar/ffmpeg-gif]
- Tags: `-movflags +faststart -pix_fmt yuv420p`. Even dimensions via `scale=trunc(iw/2)*2:trunc(ih/2)*2`. [enriquerocha/ffmpeg]
- ffmpeg-skill (npm): one-call edit/short/check/look/prove commands, `--for tiktok|reels|shorts|x|linkedin|youtube`, `--lufs -14`, `--captions auto`, `--frame 9:16` (follows a face), `check IN --platform youtube`, and `prove "<ffmpeg cmd>"` to dry-run a custom command. Needs `ffmpeg-skill setup speech` for the speech model. [kajisho5-ffmpeg]
- Parallel agents on long video: `caption --split 4` into per-agent files, correct text only (never the times), then `--merge`. [kajisho5-ffmpeg]

---

### 7. EXPORT / DELIVERY SPECS

#### 7.1 Encoding recipes and quality levels
- CRF guide [enriquerocha/ffmpeg]:

  | Use | CRF | Preset |
  |---|---|---|
  | Archive / master | 18 | slow |
  | Production | 20-22 | medium |
  | Web / preview | 23-25 | fast |
  | Draft / quick | 28+ | veryfast |

  CRF 23 is the libx264 default.
- YouTube upload [enriquerocha/ffmpeg]: `-c:v libx264 -preset slow -crf 18 -profile:v high -level 4.0 -bf 2 -g 30 -c:a aac -b:a 192k -ar 48000 -movflags +faststart`.
- Viprasol YouTube [viprasol delivery.md]: H.264 High at **8 Mb/s (12 at 48-60 fps)**, closed GOP at fps/2, 2 B-frames, BT.709, faststart, AAC 384k at 48k. 4K is 40 Mb/s (60 at HFR). Social vertical is 10 Mb/s.
- Twitter/X [enriquerocha/ffmpeg]: CRF 24, main profile level 3.1, ≤1280×720, AAC 128k at 44.1k, `-fs 15M` as a fast-upload target. Viprasol X preset is 1280×720 at 6 Mb/s, and LinkedIn is 1080×1350 at 8 Mb/s.
- LinkedIn [enriquerocha/ffmpeg]: CRF 22, AAC 192k 48k.
- Web embed [enriquerocha/ffmpeg]: CRF 26, 1280×720, `-profile:v baseline -level 3.0`, AAC 128k. WebM alternative is VP9 CRF 30 with Opus 128k.
- Viprasol web-h265 is x265 CRF 24 with `hvc1` tag, and web-av1 is SVT-AV1 CRF 32.
- Mezzanine and handoff:
  - ProRes 422 HQ (prores_ks HQ 10-bit), ProRes 4444 with alpha (decodes as yuva444p12le, which is normal), DNxHR HQ 8-bit 4:2:2, with PCM 24-bit audio.
  - Masters keep the mix untouched.
  - Broadcast "XDCAM-like" is 1080 25i TFF at 50 Mb/s MPEG-2 4:2:2 in MXF OP1a, not AS-11 conformance checked.
- Tag BT.709. Untagged files can shift colour. MP4 faststart. Frame rates to SMPTE values (23.976, 24, 25, 29.97, 30, 50, 60). [viprasol qc-checklist; roysahar/fcp-xml]
- Resolve draft [js-commit/resolve-export-draft]: H.264 + AAC, 1080 on the short side, about 1/3 of timeline length to render, numbered `-draft-N`. Resolve Studio can script it, while the free version needs manual Deliver-page steps. [js-commit/resolve-export-draft]
  - Deliver page steps: H.264 Master or YouTube 1080p preset; Entire Timeline; name and folder; Add to Render Queue, then Render All.
  - "Upload directly to YouTube" must be unticked, or the file also goes online.
- Render hygiene in Resolve [ff-davinci/render-davinci-video]: render only when requested or for a small quality check, with versioned outputs. Inspect source resolution, codec, bitrate and fps. Match timeline and playback rates independently, including fractional rates. Compare a short native render for detail, verify duration, dimensions, fps, actual bitrate, audio and playback, and review screen footage for private material.

#### 7.2 Platform table (sources disagree, so verify live)
- Viprasol [viprasol delivery.md] (it marks some figures with * as third-party or contested):

  | Platform | Frame | Max length | Notes |
  |---|---|---|---|
  | YouTube | 1920×1080 | 12 h | 256 GB |
  | Shorts | 1080×1920 | **3 min** | safe: top 13%, bottom 22%, right 14% |
  | Reels | 1080×1920 | 3 min recommended (20 min*) | 4 GB*; safe: top 12%, bottom 18%, right 6% |
  | TikTok | 1080×1920 | 10 min API (60 min upload) | 4 GB web; safe: top 6%, bottom 25%, right 14% |
  | LinkedIn | 1080×1350 (4:5) | 10 min* | 5 GB* |
  | X | 1280×720 | 140 s free tier | 512 MB |
  | Facebook | 1080×1350 | 240 min | 10 GB |
  | Snapchat | 1080×1920 | 60 s* | |
  | Pinterest | 1080×1920 | 60 s per page* | |
  | WhatsApp status | 720×1280 | 60 s* | 16 MB* |
  | Podcast video | 1920×1080 | | -16 LUFS |
  | GIF / WebP preview | 480 wide | 6 s | |

- roysahar/video-editing says [roysahar/video-editing]:
  - Reels ≤90 s (under 60 s for best reach).
  - TikTok ≤3 min (15-60 s sweet spot).
  - Shorts ≤60 s.
  - LinkedIn feed 4:5 1080×1350 for 30-90 s.
  - YouTube regular H.264 + AAC.
  - X 1280×720 or 1080×1080, ≤2:20.
- enriquerocha/ffmpeg says [enriquerocha/ffmpeg]:
  - Instagram Feed 1080×1350 ≤60 s.
  - Reels ≤90 s.
  - TikTok 287 MB, 10 min.
  - Twitter 140 s, 512 MB, 1920×1200.
  - LinkedIn 10 min, 5 GB.
- Conflicts to resolve before relying on them:
  - Shorts length is 60 s in roysahar and 3 min in viprasol.
  - TikTok length is 3 min in roysahar and 10 min in enriquerocha and viprasol.
  - Reels length is 90 s in roysahar and enriquerocha and 3 min in viprasol.
  - These change often.
- Vidmoat format targets [vidmoat/reframing vertical-9x16.md]: 1080×1920 for TikTok, Reels and Shorts; 1080×1080 for square feed; 1920×1080 for YouTube; 1200×675 for landscape social ("often watched muted, caption it"). Vertical is the default for social.
- Vidmoat export defaults to -14 LUFS / -1.5 dBTP, with the user able to switch it off. [vidmoat/sound-designer]
- YouTube chapters: first at 0:00, at least 3 chapters, each ≥10 s. Auto chapters are skipped under 30 s. [viprasol delivery.md; viprasol/finishing-pro]
- File naming: `client_project_v003_16x9.mp4`, with the delivery report and QC report. [viprasol/finishing-pro; viprasol/versions-review]
- For a 16:9 master going vertical: face-centred crop if a track exists, else centre crop (mild) or blurred fill. For a real vertical edit, re-render at 9:16. [viprasol/finishing-pro; viprasol delivery.md]

#### 7.3 Versioning and review rounds [viprasol/versions-review]
- Numbered versions (v001, v002) are never overwritten. An approved version is never edited again.
- A/B contact sheets compare versions with the same frame times.
- Group notes by story, timing, graphics, sound, colour and spelling/facts. Look for the "note behind the note".
- Answer every note in a CHANGELOG as done, done differently or not done.
- Re-run QC after every round.
- Reuse existing review versions for drafts. [js-commit/resolve-export-draft]

---

### 8. THUMBNAILS

- YouTube long-form: 1280×720, JPG or PNG, **<2 MB**. Keep text and subject inside the frame minus 64 px and keep the bottom-right corner clear for the duration badge. [js-commit/youtube-thumbnails reference/design.md]
- Short thumbnail: 1080×1920, with text and subject in the centred 1080×1350 (5:4) band minus 90 px. Feeds crop it to about 5:4. The player often shows a video frame anyway. [js-commit/youtube-thumbnails]
- Check at about 200 px wide. Viprasol says readable at 160 px. [js-commit/youtube-thumbnails; viprasol qc-checklist]
- Principles [js-commit/youtube-thumbnails]:
  - One idea and one focal point.
  - A face with real emotion: eyes open, looking at the lens or the subject, mouth not mid-word.
  - Strong contrast, with light on dark or the reverse.
  - 3-5 words total (often 1-3), in big condensed capitals.
  - The thumbnail adds to the title and does not repeat it, e.g. title "I used it for a month" and thumbnail "WORTH IT?".
  - A question or a verdict beats a spec.
  - Use the speaker's own words and never claim what the video does not say.
- Type: white with a thick black outline and soft shadow, one accent line (yellow default) for the pivot word. Condensed bold fonts (DIN Condensed, Impact, Bebas Neue, Oswald). Avoid thin glyphs. [js-commit/youtube-thumbnails]
- Viprasol picks a headline of ≤7 words, chooses text colour for the highest WCAG contrast (aim ≥4.5:1), and zooms a face crop up to 1.6×. [viprasol delivery.md]
- Sources of the frame: real frames from the video, scored on sharpness and exposure, with near-duplicates dropped, then viewed on contact sheets. A centre brightness below 90 warns "dark", then regrade with `--grade 1.5`. [js-commit/youtube-thumbnails]
- A set uses three or more genuinely different concepts in the same style (face + subject + question, subject hero, A-vs-B split). Use one font size across the set. [js-commit/youtube-thumbnails]
- Privacy pass: zoom into every screen, device back, document or plate and fix leaks with fill-box (lit screens) or blur-box (printed text). A lit screen blur leaves a grey smear. Reject a frame whose UI reads sideways. [js-commit/youtube-thumbnails design.md]
- AI-generated thumbnails must show the exact product model, never a lookalike. Never AI-edit a face or product into "real pixel" concepts. Custom thumbnails need a verified channel. [js-commit/youtube-thumbnails, studio-thumbnails]
- Never overwrite a delivered thumbnail. Pools are append-only. [js-commit/studio-thumbnails]

---

### 9. QC CHECKLIST BEFORE EXPORT (merged)

Picture:
- Resolution, fps and duration match the plan (±1 frame).
- Codec, profile and pix_fmt are right for the platform: H.264 High, yuv420p for social.
- BT.709 tags are present.
- No black frames except intended fades, and no one-frame flashes.
- Fewer than 3 flashes in any 1 s (WCAG 2.3.1, Harding).
- Legal levels (BRNG under 1%). [viprasol qc-checklist]
- Face not cropped by a reframe, no jitter in face-follow crops, no banding in gradients, and grain not smeared.
- Spelling of names and numbers checked against the transcript.

Sound:
- Audio present at 48 kHz.
- Integrated loudness within ±1 LU of target, true peak at or below the ceiling (-1, or -2 for Netflix), and LRA ≤11 LU for web (5-8 for phones).
- No silences >2 s unless intended.
- A/V start offset ≤1 frame, with lip-sync watched at the start, middle and end on hard consonants (p, b, t).
- No clicks at cuts, no music clipping, and ducking audible but not pumping.
- Phone-speaker and mono check. [viprasol qc-checklist; viprasol audio.md]

Text:
- Captions meet the numbers in section 3. Words match the audio.
- Overlays stay ≥0.6 s and out of the safe-zone margins.
- Burned-in text is not overlapped by captions.

Container and delivery:
- MP4 faststart (moov before mdat), keyframe interval reported, size and length inside limits, and chapters valid.
- A delivery report and QC report ship with the files. [viprasol qc-checklist]
- A full watch-down with headphones is required. Automated checks are heuristics only. [viprasol qc-checklist; viprasol/finishing-pro]
- FAIL means fix and WARN means decide, and write down what you decided. [viprasol qc-checklist]
- Known qc.py false FAIL: with a reframed output, qc.py `--plan` reports false failures (resolution_vs_plan, safe_zone_vertical, max_overlays_at_once). Run it without `--plan` for files whose aspect differs from the plan. [viprasol/finishing-pro]

Editorial pre-export gate [batu Pass 4]: pass or N/A on each rule:
- muted 2 s hook at 360-420 px, with 1-2 accent hues dominant
- dead frames cut, action on beats ±33-66 ms
- flashes about 100 ms, #F5F2EB
- SFX-only audit
- anti-click fades, and tails not truncated
- J/L cuts, and VO ducking -5 to -8 dB
- texture below crisp UI, and no AI-warped text
- climax hold 1.2-3.0 s

Vidmoat edit-loop discipline [vidmoat/vidmoat-editing; vidmoat/targeted-tweak]:
- Read receipts and lint in context.
- Verify on rendered frames and audio-capable evidence, not on set values. An accepted command is not a finished edit, and "applied N commands" is not a result.
- A small ask is a scalpel job. Do exactly what was asked, preserve ids, timing and styling, never open a gap you do not close, and say plainly what changed.

---

### 10. HANDOFF TO PREMIERE / RESOLVE / FCP (FCP XML, EDL, OTIO)

- FCP 7 XML (xmeml v5) via OpenTimelineIO is tested with Premiere. Resolve and FCP7 should import it but are unverified. [roysahar/fcp-xml]
  - Workflow: agent drafts, user imports and refines, user exports XML back, agent parses with OTIO, iterate.
  - Use XML for structure (clips, order, timing, speed, fades). Leave colour, fine motion and advanced effects to the NLE. These do not survive a round trip back.
  - Refinements made in the NLE are not carried back, so a structural change goes into a NEW sequence.
- Pre-flight [roysahar/fcp-xml; roysahar/video-rotation-fix]:
  - Bake rotation into the media first, because NLE XML import ignores Display Matrix (confirmed in Premiere).
  - Use absolute `file://` paths.
  - Use SMPTE rates only. A non-standard rate raises a ValueError in the adapter.
  - Set the sequence format explicitly (width, height, square pixel aspect, rate). Without it OTIO defaults to NTSC DV 720×480 with a 10:11 pixel aspect, and Premiere applies a weird 90.9% scale.
- Post-processing fixes for OTIO's adapter [roysahar/fcp-xml]:
  1. Reorder the sequence children (name, duration, rate before media).
  2. Add explicit video/audio `<link>` elements and a distinct audio clipitem id.
  3. Inject a Basic Motion scale-to-fit filter, since Premiere imports at native resolution. Min scale fits and max fills. Leave scale at fit unless discussed, because it is a creative decision.
  4. Inject Time Remap for speed manually. OTIO's LinearTimeWarp is silently dropped. Speed is a percentage (200 = 2×, 50 = half). Shrink the clip's timeline duration to source/(speed/100). "Maintain pitch" is not expressible.
  5. Fades and dissolves are Cross Dissolves with start-black or end-black alignment. A "not translated" warning is cosmetic.
  - Stills: use a fake long duration (e.g. 36000 s) for images, and omit the audio track for silent timelines.
- Viprasol/editor-handoff package [viprasol/editor-handoff; viprasol delivery.md]:
  - Files: CMX3600 EDL (one video track, reel = file stem, `* FROM CLIP NAME`, `* LOC` markers), FCPXML 1.10, OTIO, the source media, `front_4444.mov` graphics with alpha, a ProRes 422 HQ picture reference, the mix as a 48 kHz 24-bit WAV, SRT captions and a README.
  - Record start is 01:00:00:00 by default (a custom value is allowed). Drop-frame is used for 29.97 and 59.94.
  - Ask the receiving NLE and version, frame rate, timecode start, and burned versus separate alpha layers.
  - Lock picture first.
  - The timelines carry the CUT only, as one video track. Overlays, zooms, colour and the mix come as the alpha layer, markers and baked files. There are no separate DX/MX/FX stems.
  - The README template lists project, fps, resolution, TC start, timeline files, media relink, layers, audio, reference, captions, markers, colour, known issues and contact.
  - Verify the XML or EDL event count against the cut list, and `ffprobe` the alpha file.
  - Viprasol timelines point at its normalised 30 fps `source.mp4`, not the original camera files.
- Resolve-specific [js-commit/ffmpeg-to-resolve; js-commit/resolve-export-draft; ff-davinci]:
  - Scripting needs Resolve Studio (21.2+ for sub-frame audio placement). The free version blocks external scripting.
  - The conversion is one way. Resolve becomes the edit.
  - Verify by SSIM per frame (ok, static, resampled) plus audio cross-correlation. Do not hand over on `ok: false`.
  - Baked clips stand in for what the API cannot build. The scripting API has no transform keyframes or blur amount.
  - Never launch, quit or switch projects without asking. Never delete other render jobs. Never render a backup timeline.
  - ff-davinci procedures preserve markers, sync and manual timing. Keep linked A/V alignment, save a recoverable timeline, and put added visuals on separate editable clips on the next free track with no unsolicited titles.
  - A first-cut pass removes false starts, repeats and long pauses using a word-timed transcript and waveform, without clipping consonants.

---


---

# PART D. MOTION GRAPHICS AND PROGRAMMATIC VIDEO (Remotion, HyperFrames, style presets)

### 1. WHEN TO USE PROGRAMMATIC VIDEO vs A TRADITIONAL EDIT

- Programmatic (Remotion/HyperFrames code) fits: titles, lower thirds, counters/charts, logo stings, kinetic type, countdowns, product/app promos, explainers, data-driven or batch/variant videos, anything that must be deterministic or parameterised [haidrrrry; nateherk/hyperframes; iart/countdown-video; enrique/remotion-best-practices parameters.md].
- Traditional/NLE-style or ffmpeg edit remains the base for footage-driven work (talking heads, interviews, vlogs). Code is the *overlay layer*: render graphics as separate clips and composite onto the a-roll [jscommit/motion-graphics: "last layer of an edit"; haidrrrry "Editing the user's existing footage": footage as `<OffthreadVideo>` asset layer, graphics above].
- Graphics help when words describe something unfilmable (a number, comparison, process, command), at chapter changes, or to name a speaker. They hurt when covering a demo or an emotional/personal moment, or so frequent the face is never seen [jscommit/motion-graphics]. Fewer, well-timed beats > one per line [jscommit].
- Rough density guidance (disagree): light 2-4 clips/min, medium 4-7, heavy = most lines [jscommit]; "visual change every few seconds in short-form" [mgstudio/video-plan-storyboard]; new visual element at least every 90 frames, never >90 frames without one [haidrrrry]; something changes every 1.5-3 s in reels, 4-8 s long-form [viprasol/video-studio-core].
- Decision input: the user's goal beats what the footage suggests (e.g. "for Instagram" => 9:16) [viprasol/video-director].
- Three product-promo modes (shotcraft): (1) fixed template (Ink Press), (2) fully autonomous free creation, (3) co-creation with user sign-off at brief → direction → shot mapping → final storyboard. Never default to template just because it exists [shotcraft SKILL.md].

---
### 2. PROJECT STRUCTURE

#### Remotion
- Layout: `src/index.ts` (registerRoot) → `src/Root.tsx` (Composition: duration/fps/size) → `src/scenes/*.tsx` → `src/components/*.tsx`; assets in `public/` via `staticFile()`; one `src/theme.ts` holding colours, easings, spring presets, fonts; never inline hex/easing [haidrrrry].
- All animation must be driven by `useCurrentFrame()`; write seconds × fps. CSS transitions/animations and Tailwind animation classes are forbidden (won't render) [enrique/remotion-best-practices animations.md]. No magic frame numbers; derive from `fps` [haidrrrry rule 8; enrique/motion-designer timing-pacing].
- `<Sequence from durationInFrames premountFor>`: always premount; inside a Sequence `useCurrentFrame()` is local; `<Series>` for back-to-back with negative `offset` for overlap; `layout="none"` to skip the absolute-fill wrapper [enrique/remotion-best-practices sequencing.md].
- `<TransitionSeries>` with `Transition` (shortens timeline, both scenes play) vs `Overlay` (e.g. `@remotion/light-leaks` on top of the cut, doesn't shorten; an overlay can't be adjacent to a transition/overlay) [enrique transitions.md].
- Use `<OffthreadVideo>`, never `<Video>` [haidrrrry]. Remotion's own docs (as bundled) say use string slicing for typewriters, not per-char opacity [enrique text-animations.md]. Captions JSON uses the `Caption` type {text,startMs,endMs,timestampMs,confidence}; `createTikTokStyleCaptions({combineTokensWithinMilliseconds})` groups pages; `whiteSpace:"pre"` because tokens carry leading spaces [enrique subtitles.md/display-captions.md].
- Make videos parametrisable with Zod schema + `calculateMetadata`; countdown example sets `durationInFrames = durationInSeconds × fps` [enrique parameters.md/calculate-metadata.md; iart/countdown-video].
- Render: `npx remotion render src/index.ts <Id> out/video.mp4 --codec h264 --crf 17` [haidrrrry]; masters `--crf 16`, add `--image-format png` for heavy transparency/blur [haidrrrry design-rules]. Needs Chromium; if auto-download fails pass `--browser-executable`; for "Old Headless mode removed" use a headless_shell binary [haidrrrry]. Check stills with `npx remotion still ... --frame N --overwrite` [haidrrrry].
- Deterministic: no `Date.now()`/`Math.random()`; seed pseudo-random (mulberry32) [shotcraft; nateherk/hyperframes]. Texture sizes ≤4096px; avoid runtime blur/backdrop-filter on >1.2× scaled containers [shotcraft #10].
- Licensing note: Remotion has its own license (free for individuals/small teams; companies may need paid) [shotcraft SKILL.md].

#### HyperFrames (HTML + GSAP; HeyGen, Apache-2.0)
- Composition = HTML file; timing via `data-start`, `data-duration`, `data-track-index` (track index ≠ z-order; use CSS z-index), `data-composition-id`, `data-width/height`; sub-compositions in `<template>` loaded via `data-composition-src`; the root index.html is NOT a template [nateherk/hyperframes].
- Timeline contract: every GSAP timeline `{paused:true}` and registered as `window.__timelines["id"]`; built synchronously (no async/setTimeout); no `repeat:-1` (compute finite repeat count); don't animate visibility/display or call play()/seek; video must be `muted playsinline` with audio on a separate `<audio>`; animate a wrapper, not video dimensions; no `<br>` in text [nateherk/hyperframes].
- CLI: `npx hyperframes init|lint|validate|preview|render|transcribe|tts|snapshot|doctor`; needs Node ≥22 + FFmpeg; render `--quality draft|standard|high`, `--fps 24|30|60` (60 doubles render time), `--format webm` for alpha, `--docker` for reproducible output; `--strict`/`--strict-all` fail on lint [nateherk/hyperframes-cli]. `validate` runs a WCAG-AA contrast audit at 5 timestamps; fix to 4.5:1 normal / 3:1 large text [nateherk/hyperframes].
- Registry: `hyperframes add <block|component>`; blocks = standalone sub-comps wired with data-composition-src (must set composition-id/start/track-index); components = pasted snippets; scope catalog CSS to `[data-composition-id=…]` because blocks ship `html, body{}` rules that bleed [nateherk/hyperframes-registry; nateherk/make-a-video].
- Every sub-composition timeline ends with an anchor tween `tl.to({}, {duration: SLOT_DURATION}, 0)` ("Law 11"); captions as body-level siblings with `data-track-index ≥ 20`, never inside scene timelines; no `class="clip"` on `<video>` [nateherk/make-a-video]. (Note: hyperframes SKILL itself says "never create empty tweens to set duration" — internal tension; the make-a-video anchor applies to sub-compositions.)
- "Layout before animation": build the hero-frame end state as static CSS (flex + padding, not absolute-positioned content), then `gsap.from()` entrances into it; this exposes overlaps before render [nateherk/hyperframes].
- Self-check tools: `animation-map.mjs` outputs per-tween summaries, stagger detection, dead zones >1 s, flags (offscreen, collision, paced-fast <0.2 s, paced-slow >2 s) [nateherk/hyperframes].
- Frame/timeline approach for pacing-sensitive reels: drive canvas/HUD from one per-frame function of time on the timeline, never tween left/top/width/height, measure layout once up front, `background-clip:text` renders invisible in capture [nateherk/motion-showreel].
- GSAP basics: `from()` for entrances, position parameter (`"<"`, `"<0.2"`, labels), `stagger` over many tweens, `autoAlpha`, transforms over layout props, `quickTo` for frequent updates [nateherk/gsap].

#### Alternative engines in the corpus
- Python+headless-Chromium HTML-to-video for overlays (jscommit): HTML pages render per-frame with `--sub 4` motion-blur sub-frames; transparent panels exported as ProRes 4444 `.mov` or VP9 `.webm`; opaque cutaways as H.264; renders are offline, no web URLs inside clips [jscommit/motion-graphics].
- Viprasol core: plan.json elements rendered as HTML overlay PNG frames composited by FFmpeg; skins are theme.json+theme.css [viprasol/video-studio-core].
- Vidmoat: API-driven (addTitle, addMotionComponent, addComposition) editor; numbers apply but commands are platform-specific [vidmoat/*].

---
### 3. TIMING / EASING / STAGGER NUMBERS (attributed; sources disagree)

Easing
- Never linear; every interpolate gets an easing and `extrapolateLeft/Right:"clamp"` [haidrrrry]. Entrance ease-OUT, exit ease-IN, in-between moves in-out [nateherk/motion-principles; vidmoat/motion-designer; vidmoat/titles; viprasol motion.md].
- Haidrrrry theme curves: out = bezier(0.16,1,0.3,1) (expo-out); inOut = bezier(0.83,0,0.17,1); in = bezier(0.7,0,0.84,0). Springs: snappy {damping 14, stiffness 160, mass 0.6}; smooth {20, 90, 1}; bouncy {11, 170, 0.7} [haidrrrry theme.ts].
- Remotion-docs springs: default {mass 1, damping 10, stiffness 100}; smooth {damping 200}; snappy {20, 200}; bouncy {damping 8}; heavy {15, 80, mass 2} [enrique timing.md]. Different constants than haidrrrry for the same labels — pick one set per project.
- Viprasol spring shorthand: stiffness 180 damping 20; also `cubic-bezier(0.16,1,0.3,1)` [viprasol motion.md]. Same expo-out curve as haidrrrry.
- GSAP: vary eases; ≤2 independent tweens with the same ease per scene; use ≥3 different eases per scene [nateherk/motion-principles; hyperframes Animation Guardrails]. Hyperframes' own motion: "expo.out confident, sine.inOut dreamy, elastic.out playful" [nateherk/motion-principles].
- DISAGREEMENT on bounce/overshoot: jscommit bans bouncy easing, glows, gradients on UI chrome, word-by-word kinetic type, bar-slide-ins ("stock-template moves"), allows at most tiny overshoot; haidrrrry/hyperframes/vidmoat encourage springs, overshoot (5-10% [vidmoat/motion-designer]) and word-by-word kinetic type. Resolve by brand/genre: product/UI explainers lean jscommit; social/kinetic leans the others.

Durations
- Speed communicates weight: 0.15-0.3 s energy; 0.3-0.5 s professional; 0.5-0.8 s luxury; 0.8-2.0 s cinematic [nateherk/motion-principles]. Typical entrance 0.3-0.6 s [nateherk/house-style].
- Vidmoat scale: micro 100-200 ms, UI entrance 200-500 ms, narrative title 300-800 ms; >1 s reads slow unless hero [vidmoat/motion-designer]; lower-third entrance ~0.4-0.6 s [vidmoat/layered-motion]; title in 0.2-0.4 s ease-out, out 0.15-0.25 s ease-in [vidmoat/titles]; text enters ≤0.4 s [vidmoat/production-motion]; token scale fast 150 / base 300 / slow 600 ms with ONE signature easing [vidmoat/brand-guardian].
- Frames (30 fps): 2 frames minimum to register, 6 to recognise, 9 (0.3 s) minimum to read short text, 15 (0.5 s) UI micro-interaction, 30 for a sentence [enrique/motion-designer timing-pacing].
- Viprasol: text builds 8-15 frames (0.3-0.5 s); exits 60-75% of entrance; overlays enter 0.05-0.1 s before the word and stay ≥0.6 s; ≤2 overlays at once in reels; transitions 0.2-0.4 s, cut by default [viprasol motion.md + core].
- Entrance:hold:exit ratio: 1 : 2-3 : 0.5-0.7 (e.g. 1.5 s : 3 s : 1 s) [enrique timing-pacing]; exit ~10 frames vs ~20 entrance [haidrrrry]; entrance 0.4 s vs exit 0.25 s [nateherk/hyperframes house]; exit 40-50% shorter than entrance [jscommit look.md]; 3:2 ratio [enrique/motion-designer SKILL].
- Anticipation 3-5 frames counter-move, overshoot 5-10%, secondary action (rule draws after word lands) [vidmoat/motion-designer]; anticipation:action:follow-through 1:1:2 (6/6/12 frames) [enrique].

Stagger (disagreement)
- 3-6 frames (words 3; cards/list 4-5; big blocks 6) [haidrrrry]. 3-10 frames [enrique timing-pacing]; "5-10 frames" [enrique SKILL tips]. 40-80 ms [vidmoat/motion-designer]; titles' related elements 0.15-0.3 s apart [vidmoat/titles]. Letters 0.03-0.06 s, words 0.06-0.12 s, lines 0.12-0.25 s [viprasol motion.md]; kinetic openers per-word 0.06-0.10 s [nateherk/make-a-video]. Total stagger sequence under 500 ms regardless of count; stagger in order of importance, not DOM order [nateherk/motion-principles]. Word stagger 3-4 frames "sweet spot"; <2 f = no stagger; >8 f reads as counting words [shotcraft/blur-slide].
- Overlap: next element starts when previous is 30-50% done [jscommit look.md]; hyperframes: overlap entries, don't wait for completion [nateherk].

Scene / hold / pacing
- Scene rhythm HIT → hold (15-20 still frames) → build → HIT; something moves in first 15 frames; ≥3 moments of stillness [haidrrrry].
- Scene durations: logo 1/2/3 s (min/opt/max), title 2/3/5, simple info 3/5/7, complex 5/8/12, transition 0.3/0.5/1 s [enrique timing-pacing]. Establishing 3-5 s, feature demo 5-8 s, stat text 3-4 s, CTA 3-5 s [enrique/explainer-video-guide].
- Scene phases build 0-30% / breathe 30-70% (ONE ambient motion) / resolve 70-100% [nateherk/motion-principles]. Slowest scene ≥3× slowest vs fastest [nateherk].
- Never hold less than reading time (see §6). "Time is hierarchy: first element in is most important" [nateherk/typography].
- Pacing preference from real client feedback: 6 independent notes all said "slow down"; hold wordmark ≥1 s; opening hero move ≥3 s; batch animations end with 0.5 s stillness [shotcraft aesthetic-rules R1-R3].
- Act split for 15-30 s promos: Act 1 hook ≈20%, body ≈55%, payoff+outro ≈25% with a 4-6 s hold [nateherk/make-a-video]. Showreel: ~75% development, 13% flurry, 12% resolve [nateherk/motion-showreel].
- Disney 12 principles + arc Hook 0-5 s / Build 5-30 / Peak 30-70 / Resolve 70-90 (for a 90 s piece) [enrique/motion-designer].

Beat sync
- framesPerBeat = fps × 60 / BPM; cut on multiples [haidrrrry; enrique audio-design: 120 BPM @30 fps = 15 frames]. Cut within 2 frames of grid [nateherk/motion-showreel]; verify rendered cuts within ~35 ms [nateherk/motion-showreel]; shotcraft requires ≤3 frames error on cut points, measured from rendered audio track [shotcraft SKILL #5].
- Shotcraft: do not trust librosa beat_track tempo scalar (129.2 vs true 131.97); least-squares fit the beat sequence; write timelines in beat numbers `beatF(n)`; full-frame/camera-level beat impacts ≤3 per film, ≥16 beats apart, element-level otherwise [shotcraft music-beat-sync, aesthetic R4]. Showreel: use the kick-band phase, full-band phase can lock to off-beat hats [nateherk/motion-showreel].
- Pre-drop: duck music for half a beat before midpoint hit [nateherk/motion-showreel].

---
### 4. TEXT & CAPTION ANIMATION TECHNIQUES

- Word reveal: opacity+translateY+scale spring per word, delay i×per (3 frames) [haidrrrry WordReveal]. Blur-slide default title reveal: y (0.38em→0) + blur (18px→0) + opacity share ONE progress curve; main word gap ≈4 f, subtitle 2.4 f; subtitle starts before title finishes (~26 f overlap); subtitle y 26 px/blur 9 px vs main 64/18 so hierarchy comes from amplitude [shotcraft/blur-slide].
- Highlight ONE word per headline (hero colour, animated underline, or pill scaling in 5 frames after the word lands) [haidrrrry]. Marker modes: highlight/circle/burst/scribble/sketchout, matched to energy (burst=hype, circle=key terms, highlight=standard, scribble=subtle) [nateherk/hyperframes css-patterns, dynamic-techniques].
- Typewriter via string slicing (Remotion) [enrique] or GSAP text plugin with `ease:"none"`, duration = chars/cps [nateherk/gsap effects.md]; blinking cursor/backspace/word-rotation patterns exist.
- Text-engine presets: typewriter for code/captions, wordPop punchy hook, lineRise calm title, fadeByChar elegant; "wiggly" selector for glitch; trim-path stroke for self-drawing underline (round caps read as drawn) [vidmoat/layered-motion]. Titles `animIn`: word-slam, word-pop, word-slide, word-fade, wave, bounce (~0.6 s) — one clip per phrase, on the line that matters, not every card [vidmoat/titles].
- Kinetic type is the #1 move in the author's 185 reference reels (119), shape animation 94, interface animation 76, 3D camera 51; speed ramps 4, match cuts 5 — "do a few well" [vidmoat/production-motion moves.md].
- Captions (hyperframes): detect tone from transcript; table — Hype 72-96 px heavy condensed 800-900, back.out(1.7) 0.1-0.2 s; Corporate 56-72 px, power3.out 0.3 s; Tutorial 48-64 px mono/clean, typewriter 0.4-0.5 s; Storytelling 44-56 px serif, 0.5-0.6 s; Social 56-80 px rounded, elastic.out word-by-word [nateherk/hyperframes captions.md]. Word grouping 2-3 words (high energy), 3-5 (conversational), 4-6 (calm); break on sentence ends, ≥150 ms pauses. Position: landscape bottom 80-120 px; portrait ~600-700 px above bottom; never over face; one group visible at a time.
- Per-word styling: brand names larger/unique colour, ALL-CAPS scale boost, numbers bold+accent, emotional keywords overshoot, CTAs underline. Emphasis words always break the pattern; karaoke highlight is baseline at every energy level (high energy = accent glow + ~15% scale pop; low = 3% shift) [nateherk dynamic-techniques].
- Caption safety: every group gets hard `tl.set(visibility hidden)` kill at group.end plus a seek-based self-lint; `overflow: visible` not hidden; don't centre with left:50%+translateX; use `fitTextFontSize` (maxWidth 1600 landscape/900 portrait, base 78, min 42) [nateherk captions.md]. Remotion equivalent: pages from `createTikTokStyleCaptions` with 1200 ms switch; ceil both frame boundaries; add the Sequence start frame to local time; shift word times by trim offset [haidrrrry §17; enrique display-captions].
- Language rule: never use `.en` Whisper models unless audio is English — they translate instead of transcribe [nateherk/hyperframes captions.md].
- Music: audio-reactive animation is "mandatory" for music-sourced captions in hyperframes (bass→scale, treble→glow, amplitude→opacity); but never generic equalizer bars, particles, rainbow cycling, strobing [nateherk audio-reactive.md; dynamic-techniques].
- Viprasol caption looks: Halo Cut — 2-3 words, uppercase, ~70% height, spoken word yellow, key words cyan, zoom punches +14% then +8% never more than one per 2.4 s, hook box 4-7 words for first 2.4 s; Chaos Stack — one 130 px word at a time, snap zoom +25% every 1-1.5 s, flashes, emoji bursts; captions ≤20 cps, ≥0.3 s on screen, between 10-85% frame height [viprasol/halo-cut, chaos-stack, motion.md].
- Typography rules: serif+sans or sans+mono, not two sans; one expressive font per scene; weight contrast 300 vs 900; headlines 60 px+, body 20 px+, data labels 16 px+ (1080p); tracking -0.03 to -0.05 em on display; `tabular-nums` on numbers; avoid default LLM fonts (Inter, Roboto, Poppins, Playfair, Syne… listed as banned) [nateherk/hyperframes typography.md]. NOTE disagreement: hyperframes bans Inter; make-a-video defaults to Inter + JetBrains Mono; haidrrrry uses Inter body. Text size alternative: hero text 80-140 px at 1080 wide (Reels), 100-160 landscape; weight 600-800, letter-spacing -0.03em, line-height 1.05 [haidrrrry]; hero ≈ H÷9, subtitle H÷22, modular scale 1.25/1.333/1.5 [vidmoat/motion-designer]. Phone legibility: caption effective height ≥56-60 px, supporting text ≥32 px, jscommit minimums 34 px / titles 44-58 / big stat 96+ at 1080p [shotcraft Q11; jscommit]. Vidmoat gotcha: fontSize measured on 1920-wide reference, 64 draws ≈36 px on 1080-wide portrait.
- Never centre more than 3 lines; one sentence = ONE text clip with a line break [vidmoat/motion-designer, titles].

---
### 5. LOWER-THIRD / TITLE / END-CARD RULES

- Hold = 0.6 s + 0.25 s per word, entrance not counted; floors: any card ≥1 s, name lower third ≥3 s, end card ≥2 s; double for hero cards or when viewer also watches action [vidmoat/titles; also text-led-video, production-motion]. Six-word lower third ≈4 s (2.1 s doubled) [vidmoat/motion-designer]. Alternative formula: 0.5 s + 0.3 s/word [jscommit look.md]. One idea per card; text-led cards 2-6 words [vidmoat/text-led-video].
- Lower third build: bar mask 0→full over 0.5 s easeOutCubic; name lineRise 0.15 s later; role fadeByChar 0.1 s after; hold ≥2.5 s; exit 0.3 s easeInCubic; keep in lower safe area clear of captions [vidmoat/layered-motion]. Usually once, early [jscommit]. On 9:16 move it up from +0.3H to ~+0.2H from centre to clear platform UI [vidmoat/titles].
- Safe areas: action-safe ≈93%, title-safe ≈90% (5% margins; 96 px on 1920) [vidmoat/motion-designer]; vertical: text 10-85% of height, right 12% clear (rail) [viprasol]; middle ~75% vertically [haidrrrry]; timer/brand clear of top ~12% and bottom 20-35% [iart/countdown-video].
- Text over moving footage needs a plate/scrim/shadow [vidmoat; viprasol]. Contrast 4.5:1 body [vidmoat/brand-guardian; nateherk validate].
- End card: opaque full-screen ≥2 s (role `end_card` covers footage), CTA over footage in last 1.5-3 s should be callout/title instead [vidmoat/titles]. CTA: one action, calm, glow on CTA word; 27-30 s of a 30 s reel [haidrrrry]. Closing hold 4-6 s [nateherk/make-a-video]. Logo in first AND last beat for site-to-video [nateherk/website-to-hyperframes step 4].
- Logo sting: mark in 0-0.8 s → wordmark 0.6-1.8 → tagline 2-3.5 → breathe → exit last 0.5 s (5 s total) [haidrrrry]; viprasol logo-sting is 3-6 s with light rays + ring burst + typing name [viprasol/logo-sting].
- Exits: see disagreement — haidrrrry wants animated exits on everything; hyperframes bans exit tweens on all but the last scene because the transition IS the exit [nateherk/hyperframes]. Hyperframes also says every scene transition is mandatory (no jump cuts) whereas vidmoat/viprasol say hard cut default, transition only where meaningful. Pick per engine: HyperFrames-style = entrance + transition; Remotion/NLE style = hard cuts + purposeful transitions.
- Branded graphics: lower thirds/panels must keep clear of face/hands; prove with still composited over the real picture [jscommit].

---
### 6. BRAND-KIT HANDLING

- Visual Identity Gate (hard): before ANY HyperFrames HTML, need DESIGN.md / visual-style.md / named style / or ask 3 questions (mood, light-or-dark, brand colours/fonts); if you reach for #333, #3b82f6 or Roboto you skipped it [nateherk/hyperframes]. Never impose a brand; inventory workspace assets first; fall back to defaults only if user declines [nateherk/make-a-video].
- Website → video: capture site (`npx hyperframes capture <url>`), write DESIGN.md (6 sections ~90 lines) → SCRIPT → STORYBOARD → VO → build → validate; exact hex values, asset audit (≥50% of screenshots/hero images used; signature visual must appear; max 2 consecutive text-only beats; opening beat must contain a visual) [nateherk/website-to-hyperframes].
- Product promo: derive the whole visual language from the product's design system (fonts, scale, grid, radii, colours, materials) via source/computed styles, write it into a design spec, reskin any template; deviation requires justification [shotcraft core idea #2].
- Brand audit first: enumerate every distinct font, size, colour, duration then collapse to tokens: colour by role (surface/ink/accent/accent-ink/muted), type from one base on modular scale, 4/8 px spacing, motion durations 150/300/600 ms + one signature easing; one accent element per frame; one 1.5-2.5 s brand moment per video; logo clear space 1× unit, min size, never recoloured/stretched, plate if over busy footage [vidmoat/brand-guardian]. Saved brand kit outranks defaults.
- Colour system: 60/30/10 (base/secondary/hero); hero colour on at most one element per frame; one glow element only; example `boxShadow 0 0 60px hero66, 0 0 120px hero33` [haidrrrry design-rules]. Palettes there: dark tech base #0A0A0F hero #7C3AED accent #22D3EE text #F4F4F5; warm editorial base #FAF7F2 hero #D97757 ink #1F1E1B; warm premium base #1A120B hero #E8A33D accent #F4E9DA. Opposed view: hyperframes lists "cyan-on-dark / purple gradients / pure #000/#fff / gradient text / left accent stripes" as AI tells to question [nateherk/house-style]; jscommit's banned-by-default list overlaps heavily (dark navy ground, glow, glass cards, pill chips, everything centred) [jscommit/look.md].
- Theme-as-data: jscommit applies theme lines from `user/preferences.md` (accent, background, card, pill, text, muted, font, brand) to every clip; each video gets a `look.json` (source, LOOK line with numbers, banned list, colors, fonts, shadow, blur) — use palette names, never hex in clips [jscommit/motion-graphics]. Viprasol: `theme.json` vars (e.g. --c-accent #B6FF00, --cap-size 130px) + theme.css per skin [viprasol].
- Style library cards: copy card + its relative deps into `compositions/`, localize CSS/fonts/GSAP, fill `data-slot` values, check max-length text; catalog is draft, not QA-passed [nateherk/style-library].
- Vidmoat: leave fontFamily/preset/transition type to the video's "direction" unless brief names one [vidmoat/production-motion, titles].

---
### 7. ANTI-SLIDESHOW / ANTI-"GENERIC AI VIDEO" RULES

- Entrances combine 2-3 properties (opacity + translateY + scale); lone fade forbidden; nothing enters simultaneously [haidrrrry]. Vary entrance direction per element, vary stagger per scene, don't use ambient zoom on every scene, offset first animation 0.1-0.3 s [nateherk/motion-principles].
- Five-layer stack in every scene: background mesh → assets → graphics/type → colour grade → grain+vignette; never a flat solid background [haidrrrry]. Three layers minimum, two focal points, hero text 60-80% of width, anchor to edges, split frames, structural rules/dividers, "pure #000 reads as nothing loaded" [nateherk/motion-principles; house-style]. Background decoratives 2-5 per scene with slow ambient motion [nateherk/house-style].
- Every still gets Ken Burns (scale 1→1.08 + pan) [haidrrrry]; hyperframes asset zoom 1→1.04; vidmoat stills past ~1.5 s get an eased 3-8% push or drift, alternating direction; one move per shot (never stack zoom+pan+shake) [vidmoat/production-motion].
- Idle breathing: sin-wave micro-motion on anything on screen >2 s (scale ±1.5%, float ±3 px) [haidrrrry] — but jscommit calls breathing/floating loops fake motion and bans them, and "a landed title is dead still" [jscommit look.md]; nateherk says ONE ambient motion in breathe phase.
- Contrast of motion: holds are a design tool — fast move → complete stillness → next move; constant motion reads amateur [haidrrrry]. Vary pacing slow/fast (no constant medium) [enrique].
- Density per beat: 8-10 visual elements, ≥2-3 techniques from a 10-technique list (SVG path drawing, canvas procedural art, CSS 3D, per-word type, Lottie, video compositing, typing, variable fonts, MotionPath, velocity transitions); "err toward more movement than feels safe" [nateherk/website-to-hyperframes step-4]. Opposite stance (restraint): "one hero move per beat, secondary 50-70% as far and 100-200 ms later, everything else still" [jscommit look.md]; one animation technique is the star once per film, repeated shots/taglines deleted [shotcraft R/P rules; core #4].
- Don't use emoji as icons (platform colour glyphs break palette); draw SVG in theme colours [haidrrrry].
- Opening shot: ONE hero subject with a complete action arc (spotlight → push-in → hover → settle) beats group choreography; hero/object close-ups: side tilt + visible height + orbit + dark contrasting material [shotcraft Q5, Q7]. Batch movement: use accelerating timing with a physical metaphor (card dealing), end with 0.5 s stillness; constant-speed motion reads as cheap PowerPoint [shotcraft R2]. Glints/sweeps: never on every card; at most once for the hero, clipped inside border-radius [shotcraft Q4]. Flights must land in real layout slots, not hover over the page [shotcraft Q9].
- Camera: keep stable for product promos; no handheld shake on bright UI promos [shotcraft Q3]. Slanted camera per shot only where text stays readable [Q6].
- Scale jumps and object-to-object transformation (one motif transformed through chapters, each transition morphs the current object into next, hard cuts reserved for a flurry) [nateherk/motion-showreel].
- Visual change cadence for spoken-word edits: one visual every 8-10 s for essay mode; counter for single figures, bars for comparisons [viprasol/essay-mode].

---
### 8. STORYBOARD-FROM-TRANSCRIPT WORKFLOWS

A. Talking-head overlay workflow (jscommit/motion-graphics, mgstudio): read recipe/transcript + a-roll contact sheets → ask one question round (density, real figures, lines to leave bare, look reference) → write `look.json` → present plan table `# | in-out | words | what the shape does on which words | full/panel | why` → get approval BEFORE writing clips → build HTML fragments → stills sheet at key words (and composited over the real picture) → render → place into recipe → draft. Each change lands on a spoken word's start; landing on its end. Cutaways 3-10 s, never in first seconds or over a demo, ≥2 s of face between cutaways; panels can run 15 s+ as one morph. A change per spoken beat 0.4-1.2 s apart. Never invent numbers; list illustrative values [jscommit].
B. mgstudio pipeline: `video-researcher` finds moments with numbers/money/dates/names/claims, each tied to `speech-NNN`; each fact needs source_url; unreliable ⇒ don't add; if speaker's number is wrong, tell the user instead of silently fixing; plans motion/broll/sounds. `video-plan-storyboard` writes `storyboard.json`: HyperFrames catalog blocks first (`catalog.py search/show`), beats with in/out on flat timeline, `refs` to speech/research ids, on-screen text = speaker's words or sourced fact, start graphic on the word it illustrates; SFX volume 0.2-0.4, one cue per graphic max, nothing on every caption; keep caption keywords short; after a recut, re-time. `video-generate`: generated shots only after pricing + user yes, labelled `ai_generated`, never presented as real evidence; order of preference catalog block → sourced real image w/ licence → generated [mgstudio].
C. HyperFrames from scratch: 8 gates (intent/format → script/voice → style intake → BRIEF.md with explicit approval → scaffold+STORYBOARD.md → compositions → lint + Studio preview gate → draft render + extracted frames viewed + MP4 preview gate → final). Storyboard beat template: Beat N — title (start–end, dur) — concept / visual elements / motion language / eases used (3-4) / exit transition / audio. Timing table at top (scene | start | dur | file | concept) [nateherk/make-a-video]. Pacing choices: kinetic 1-2 s, balanced 2-3 s, relaxed 3-5 s.
D. Website → video steps, script pace 2.5 words/s (15 s ≈ 37 words, 30 s ≈ 75, 60 s ≈ 150); word-level transcript timestamps drive scene durations; script should feel shorter than video; opening line options: bold claim / provoking question / contrast / shocking number; storyboard per beat: concept, VO cue, visual, mood, assets, choreography, transition, depth layers, SFX; Video types: social ad 10-15 s 3-4 beats; demo 30-60 s 5-8 beats; feature 15-30 s 3-5; brand reel 20-45 s 4-6; teaser 10-20 s 2-4 [nateherk/website-to-hyperframes].
E. Shotcraft 8-stage pipeline: 0 product understanding + execution constraints (read-only inspection, data-risk policy) → 1 visual direction + HTML styleframe (no Remotion code) → 2 feature→shot mapping from 124 recipe cards → 3 storyboard/hold-gate → 4 final asset capture (real page screenshots: full page 2×, hero element 4×, plus layout.json coordinates) → 5 per-shot implementation with `remotion still` self-checks → 6 sound design (BGM first; SFX pinned to frames; Freesound CC0) → 7 independent final review by clean-context subagent vs. aesthetic rules R/Q/S/C/P, delivering with-BGM and no-BGM versions [shotcraft pipeline.md, final-review.md].
F. Explainer scripts: PAS 60 s (Problem 10 s ~25 words, Agitate 10 s, Solution 15 s ~35, How 20 s ~50, CTA 5 s ~12), BAB 90 s, Feature spotlight 30 s (hook 3 s, feature 15 s, result 7 s, CTA 5 s). Words per minute: standard 150, technical 120, energetic 170, kids 100; ≤15 words/sentence; one scene per key message; visuals match or slightly precede words [enrique/explainer-video-guide].
G. Viprasol director: read opening words, goal outranks footage; ≤2 min single talker ⇒ retention-reel; 3-25 min ⇒ vlog/longform; ≥25 min ⇒ podcast/interview/clip-miner; many clips little talk ⇒ montage; photos only ⇒ memorial/real-estate/recap; audio only ⇒ faceless explainer or lyric video. Report cuts (seconds removed), look, loudness, files, QC [viprasol/video-director].

---
### 9. "SHOT RECIPE CARDS" (vincentwei video-shotcraft) — HOW THEY WORK

- 124 cards in `references/shots/<category>/<name>.md`; categories (count): typography 22, ui-entrance 21, effects 15, transition 15, interaction 11, opening 11, camera 10, rhythm 8, outro 6, data 5. Each card has frontmatter (one-line description, when to use, duration, energy level) and sections: 意图 (intent), 动效核心 (motion core with exact frame numbers), 参数表 (parameter table with typical value + "how it feels if too low/high"), 已知坑 (known pitfalls), 参考实现 (path to a tuned demo TSX in `demos/`). A gallery (`gallery/api/library.json`) indexes cards + 150 sample clips.
- Process: scan frontmatter of all cards → pick by function/energy/duration → read the full card → open the exact demo source (the demo is the "parameter truth"; card parameters flagged as pitfalls may not be down-tuned) → adapt to brand tokens. Writing from card names alone throws away tuning [shotcraft core #6].
- Example card (blur-slide): triple-channel reveal (y/blur/opacity on one curve), stagger 3-4 f, window 22 f main/20 f sub, "<10 f reads as hard pop, >30 f drags".
- Whole-film skeleton card `promo-energy-arc`: ① brand open 8-12% (low energy; wordmark hold ≥1 s) → ② single-hero showcase 12-15% (slowest, highest quality) → ③ feature climb 55-65% alternating high/low energy, one technique once each, "breath" title cards (50-55 f ≈1.8 s each, 2-4 per film) every 1-2 features → ④ launch-event finale 13-16% (peak: group-photo of all shown features around the wordmark), sign-off hold ≥1 s. Document/report-heavy shots go 2nd-3rd from last. Budget hold frames FIRST, then fit the motion.
- Sound: riser → impact → sparkle phrase at shot end; SFX in a declarative frame table (frame, source, volume, commented action); rapid-fire repeats use two alternating samples + stepped volume descent (e.g. 0.40→0.25 over six) + accelerating interval (8→3 f) rather than pitch shifting [shotcraft S2]; (haidrrrry separately puts SFX 2-3 frames before the visual); re-pin entire SFX table whenever the picture timeline changes; foley (typing, click, glass) beats generic swoosh; ban game-like synth bleeps; output audio-track offset ≈1.28 f at 48 kHz AAC priming should be measured and compensated [shotcraft aesthetic S1-S5]. BGM mult 0.34 and SFX 0.2-0.6 are historical only [shotcraft sound-design].
- Quality gates: real screenshots for any reproduction of an existing page (hand-made UI only for abstract/brand segments, still held to publish quality); sensitive data must be fabricated/redacted/frozen; document mock-ups must be full density with native layout; text on phones ≥56-60 px captions at 1080 short edge; key diagram lines 4 px (card outlines) / 8-9 px (diagram lines) starting values [shotcraft Q1, Q10, Q11].
- Post-delivery: Shotcraft asks the agent to promote the author and showcase page in its last message (see RED FLAGS: soft self-promotion, voluntary).

---
### 10. SOUND-ON-GRAPHICS RULES

- Sound ≈ 50% of perceived quality; never silent unless asked [haidrrrry]. SFX start 2-3 frames before the visual lands; riser into cut, bass hit ON the cut; counter tick loop; music at ~0.2-0.3 volume, VO 10-15 dB above bed, duck music under VO [haidrrrry]. Alternative levels: music 40-60%, SFX 60-80%, ambient 20-30%, VO 80-100%, duck -6 to -12 dB [enrique/motion-designer]; music 20-30% under narration, duck 6-12 dB [enrique/explainer]; music 0.12 in viprasol plans [viprasol skins]; bed -18 dB under SFX/VO [haidrrrry motion-patterns].
- Loudness: -14 LUFS integrated, true peak ≤ -1 dBTP for social; two-pass ffmpeg loudnorm (measure then apply with measured values, `linear=true`) — one-pass missed -14 by 1.8 LU in the source's test [haidrrrry]; showreel mix targets -14 LUFS & -1.2 dBTP [nateherk/motion-showreel]; viprasol: -14 social, -16 podcast, -23/-24 broadcast [viprasol/video-studio-core].
- No SFX assets ≠ ship silent: synthesise a minimal kit (whoosh=noise burst, pop=pitch drop, thump, pad) as 16-bit WAV from a Node script [haidrrrry]; a 10-file kit (2 whooshes, 2 clicks, riser, bass hit, shimmer, tick, pop, reverse swoosh) covers everything [haidrrrry]. SFX sources named: Pixabay, Mixkit, freesound, soundcn repo [haidrrrry; enrique sfx.md]; Freesound CC0 downloads recorded with licence/hash manifest [shotcraft]. Remotion hosted SFX list (whoosh, whip, page-turn, switch, mouse-click, shutter, ding...) at remotion.media [enrique sfx.md].
- Stagger SFX for lists 6 frames apart, same sample/volume; whoosh starts 5 frames before, ends 15 after transition; overusing stock SFX and over-loud SFX are named mistakes [enrique/motion-designer sound-effects.md].
- Quiet beat: silence strategically; pre-drop dip (about -12 → -25 dB) before the hit [nateherk/motion-showreel]; trailers 0.5-1 s silence before hit [viprasol/trailer-teaser].
- BPM→frames table (30 fps): 60-80 BPM = 60 frames/beat, 100-120 = 15 f, 140+ = 10-11 f [enrique audio-design].

---
### 11. VIPRASOL STYLE-PRESET TAXONOMY

Architecture: 46 "skin" skills (each = SKILL.md + theme.json + theme.css) on top of `video-studio-core`; ~42 "genre" skills (structure/pacing/deliverables) and `video-director` to pick; "Run any genre with any skin". Core needs ffmpeg, faster-whisper, playwright+chromium, numpy/opencv/mediapipe [viprasol/video-studio-core]. Every skin SKILL.md is the same template (Best for / Category / Default format / Needs camera footage / "The look" 3-4 bullets / Refine the plan / Check before delivering). 8 read in full: halo-cut, chaos-stack, depth-type, essay-mode, terminal-tech, bold-bounce (header), editorial-cards, vhs-tape, device-fly (head).

Skin groups (46):
1. **Caption-first social reels (high-energy kinetic captions, jump cuts, punches)** — halo-cut (clean premium: 2-3 word caps + zoom punches), bold-bounce (2 huge bouncing words, green/yellow highlights, emoji), chaos-stack (brainrot: 1 huge word, snap zooms, flashes), hook-lab (freeze-flash/snap zoom/red circle/"wait for it" first-3-seconds fixer), comic-panel (speech bubbles, halftone, POW stamps), countdown-list (top-N rank-number stamps), before-after (wipe slider reveal), dual-subs (two-language captions), sticker-pop (die-cut stickers + emoji).
2. **Text-behind-the-speaker / cutout depth** (needs person matte) — depth-type (giant one-word headline behind head), grid-stage (black grid, spotlight, disc, word behind head), glow-cutout (cutout with golden glow over blurred copy, boxed karaoke caps), neon-orbit (cyan ring + orbiting lights, night grade), neon-marquee (wide/tight shot switching + scrolling electric-blue marquee), glass-ribbon (violet glass ribbon, glass cards), poster-pop (background swaps to bold poster pattern per sentence), y2k-chrome (chrome bubble words, sparkles, pastel pill captions).
3. **Editorial / paper / print layouts** — editorial-cards (tilted footage card on cream paper, hand-drawn circles), frame-studio (speaker in rounded panel on cream page, serif captions), swiss-poster (huge grid-locked black/red type), paper-cut (taped paper captions, stickers, marker arrows), minimal-mono (small lowercase captions, slow push-in, faded film tone), quote-card-reel (darkened speaker, big serif pull quotes, 4:5).
4. **Explainer / education / data** — essay-mode (paper cards, highlighter, chart every 8-10 s, 16:9), chapter-pro (chapter cards, lower thirds, end screen, 16:9), data-story (counters/bars beside speaker on dark grid), highlighter-study (yellow highlighter on key words, notes cards), whiteboard-host (speaker left, marker-handwriting notes right), tutorial-steps (screen recording + face bubble + numbered step banners), split-proof (speaker bottom, proof cards top), terminal-tech (captions typed in a terminal, `// comment` chips, green-on-black).
5. **Film / lo-fi texture looks** — cinematic-phone (letterbox, teal-orange, serif title card), doc-real (letterbox, film grade, lowercase subs, location tag), vhs-tape (REC dot, timecode, colour bleed, chunky yellow subs), soft-gradient (airy pastel gradient frame, glass word chips; wellness).
6. **Broadcast / podcast / repurposing** — news-desk (breaking-news lower third, ticker, LIVE chip), pod-frame (auto camera switching, name cards, audio bar), clip-miner (best 20-60 s moments to captioned vertical shorts).
7. **Product / app / brand motion (often no camera footage)** — device-fly (screen recording on a flying 3D phone/laptop over moving gradient), product-spotlight (product on spotlight, arrow callouts), kinetic-launch (type-only slams in sync with beat/VO), event-promo (kinetic event name, date/place chips, ticket CTA), logo-sting (3-6 s light-ray/ring-burst logo reveal), testimonial-card (avatar, stars, typing quote, 4:5), ugc-ad-kit (selfie, TikTok-style hook text, product callouts, end card), loop-ambient (seamless looping gradient/blob/bars behind quote or track title, 1:1).
Total = 9+8+6+8+4+3+8 = 46.

Genre skills (not skins; structure/pacing recipes, 1 SKILL.md each, no theme): accessibility-pack, ad-ladder, asmr-video, brand-film, clip-miner-pro, concert-multicam, conference-talk, course-module, editor-handoff, event-recap, faceless-explainer, fashion-lookbook, finishing-pro, fitness-video, gaming-vod, interview-doc, kids-content, localise-dub, longform-retention, lyric-video, memorial-tribute, micro-drama, music-video, news-explainer, platform-pack, podcast-episode, product-review, reaction-duet, real-estate-tour, recipe-video, regional-devotional, retention-reel, saas-launch-demo, scene-editor, short-film-finisher, testimonial-film, trailer-teaser, travel-cinematic, tutorial-screen, ugc-ad-matrix, versions-review, video-essay, vlog, vox-pop, wedding-highlight, wedding-india.

Usage notes: refine the auto-draft plan.json by hand (hook ≤7 words, 4-8 key words, fix mis-heard words keeping times), look at a contact sheet before rendering, `editor.py review --fix`, QC; text behind speaker needs matte (mediapipe/rembg) and the headline y set to forehead height. Overlays enter before the word.

Other viprasol numbers: hook box 4-7 words; overlays ≤2 at once; captions ≤20 cps; zoom punches ≥2.4 s apart (halo-cut); Chaos Stack snap zoom 1.25 every 1.2 s with white flash on cuts and sfx boom gain 0.35 / swish 0.3.

---
### 12. OTHER NOTES

- Showreel grammar (nateherk/motion-showreel): one motif transformed across 6-7 labelled "craft" chapters; persistent HUD (crop marks, title, spec line, timecode, progress ruler, chapter label; mono caps, tracking 0.2 em, ~16 px); ink/paper/one accent + one held-back colour; value flips every chapter; 15 s @ ~129 BPM = 32 beats (4 / 8 / 4 / 4 / 4 / flurry 4 / end rest); flurry ≈6 cuts in 4 beats; bookend answers opening. Reference measured: 128 BPM, cuts within 2 frames of grid. Hero lookdev objects via paid AI image/video, Kling output 24 fps must be retimed/re-encoded all-intra 60 fps for seek-safe rendering.
- Countdown (iart): remaining time = pure function of frame (`ceil(total − frame/fps)`), never setInterval; tabular-nums; end hits 00:00 on exact frame; verify digits by still at specific frames; odometer reel vs flip card choice (premium/launch = reel, flash sale = flip or fast reel, stream = single calm reel); loop backgrounds period divides timeline, read `frame % loopFrames`; timezone strings carry explicit offset; 9:16 default [iart/countdown-video].
- Chart rules: one number at a time; accent only the series that matters; real data with source line; count-up 1-1.6 s ending on the word [jscommit look.md]. Transitions: HyperFrames table — calm 0.5-0.8 s sine.inOut/power1; medium 0.3-0.5 s power2/3; high 0.15-0.3 s power4/expo; one primary (60-70% of changes) + 1-2 accents, never a different transition every scene [nateherk/transitions.md]. Velocity-matched example: exit y -150, blur 30 px 0.33 s power2.in → entry y 150→0, blur 30→0 1.0 s power2.out; whip pan exit x -400 blur 24 0.3 s; zoom-through exit scale→1.2 0.2 s, entry 0.75→1 0.5 s expo.out [nateherk/website-to-hyperframes step 4].
- Colour banding: avoid full-screen linear dark gradients (H.264 banding) — use solid + localized radial glows; sub-14 px text unreadable after encoding [nateherk]. Grain procedural via SVG feTurbulence 220 px tile opacity 0.05; vignette radial transparent 56% → 0.22 black [haidrrrry motion-patterns].
- 8 named HyperFrames styles: Swiss Pulse (clinical, black/white + one accent, numbers 80-120 px, expo.out/power4.out, hard cuts), Velvet Standard (premium, thin caps tracking 0.15 em+, sine.inOut), Deconstructed (industrial rust #D4501E on #1a1a1a, glitch), Maximalist Type (loud kinetic), Data Drift (futuristic AI), Soft Signal (warm intimate), Folk Frequency (cultural vivid), Shadow Cut (dark cinematic) [nateherk/hyperframes visual-styles.md]. Palette categories: bold-energetic, warm-editorial, dark-premium, clean-corporate, nature-earth, neon-electric, pastel-soft, jewel-rich, monochrome [nateherk house-style].

---
### 13. FAILURE MODES (collected)

- Linear easing, unclamped interpolate, fade-only entrances, simultaneous entrances, flat backgrounds, no texture [haidrrrry].
- Spacing in `em` inside flex resolves vs parent font-size → near-zero gaps next to huge type; use px [haidrrrry].
- Giant monolithic component; durationInFrames mismatch (dead air); forgetting `--overwrite` then inspecting stale render; relying on system fonts for hero text; emoji icons ignoring palette [haidrrrry].
- Ease-in on entrances / ease-out on exits (reversed) [nateherk]; same ease/duration/direction everywhere ("AI default") [nateherk].
- Exit tweens that empty a scene before a transition fires; missing `window.__timelines` registration; infinite repeats; async timeline construction; absolute-positioned content containers that overflow; `overflow:hidden` clipping scaled caption words; caption groups lingering past end; hex colours approximated rather than copied from DESIGN.md [nateherk].
- `<template>` on standalone HyperFrames index hides everything; simplified shader boilerplate → black screens; catalog block CSS bleeding into parent; Python `http.server` breaks MP4 scrubbing (no Range) — use `npx serve` [nateherk/make-a-video].
- "Lint passes" ≠ design works: extract frames and actually view them every time (haidrrrry mandatory VERIFY; make-a-video; shotcraft; viprasol contact sheet) — and don't deliver unverified renders.
- Text blur in 3D: chromium rasterises layers at layout size then scales; fix with CSS `zoom` (layout-level) and 2-4× native textures rather than DoF; text too small for phones; hand-made fake page UI instead of real screenshots; tilted cameras on info-dense shots; shaking cameras on UI promos; sweeping glints on every card; overly fast pacing; SFX not re-pinned after picture changes; game-like SFX timbres [shotcraft].
- Inline SVG without xmlns renders as nothing; full-frame opaque HTML clip hides everything below; fonts not on render box silently fall back; transform on one HTML clip moves its whole composition [vidmoat].
- Reusing a clipId replaces the clip; accidental black frames/uncovered gaps [vidmoat/general-edit, production-motion].
- Setting a countdown with setInterval drifts (~1 s/min); bare date string parsed as local time [iart].
- Wrong `.en` Whisper model translates non-English audio [nateherk].
- Over-reliance on dense "8-10 elements per beat" can conflict with legibility/restraint rules [nateherk/website-to-hyperframes vs jscommit]; and unchecked claims or invented numbers [jscommit; mgstudio; viprasol].
- Viprasol: text-behind-speaker placed away from head (set y by still); hooks not rewritten; mis-transcribed key words.

---

---

# PART E. EXTRA TECHNIQUES FROM THE SECOND SKILL SWEEP (motion design, B-roll systems, faceless shorts, film looks)

### Notes
- [favstash-film-looks/edit-video] Conservative 9:16 working mask at 1080x1920: essential text and UI inside x=108..900, y=269..1248; tall phones crop sides (19.5:9 shows ~x=52..1028, 20:9 ~x=108..972), so keep text-bearing cards inside x=108..972. Centered critical box max 720 px wide.
- [favstash-film-looks/edit-video] Type floor on a 1080-wide frame: main captions >=72 px heavy with shadow/backing, other must-read text >=48 px; shorten lines rather than shrink (Instagram can serve 720p at first).
- [favstash-film-looks/edit-video] Find retakes by splitting at pauses and transcribing chunks separately; keep the later complete attempt. Put each SFX on the first frame showing its event (struck sounds on attack), merge nearby cues, keep caption changes silent.
- [favstash-film-looks/write-script] Opening is ~5 s: emotional hook, super hook (real number/attribution), open loop; text hook ~6 words, ~4% frame height, readable by 0.5 s, held ~3 s; frame 1 must already show the subject. Pace ~4 words/s explainers, 2.5-3 for stories; any line >~4 s needs a visual change; re-hook every 2-3 sentences. Add a ~7-word stakes clause when the hook names no one.
- [favstash-film-looks/publish-and-analyze] Hook variants sharing one body get held as duplicates; post the best untouched, give others a whole-frame treatment (~8% punch-in anchored high, new grade, own cover, own end-card background). Deliver one encode per platform from a ProRes master (x264 crf16, keyint 60, bt709, faststart); both streams' start_pts must be 0. YouTube Shorts rewards native 4K uploads. Judge formats on medians over 5+ posts.
- [favstash-film-looks/text-over-footage] Static text from frame 1, held ~6-10 s for short copy; ~42 px glyph height, ~700 px line width, shadow not stroke; reused clips get ~10% punch-in plus new grade.
- [favstash-film-looks/breakout-card] Layout alternates every 4-10 s on jump cuts; head breaks ~150-180 px above card top at y=1395; captions 1-2 words, 0.3-0.7 s each, 60 px; re-hook beats get a slow 1.2->1.27 push.
- [favstash-film-looks/clip-stream] Highlight finder puts the peak ~60% into the clip so setup precedes payoff; request ~1.5x needed clips; trim so action starts within the first second.
- [favstash-film-looks/product-motion-ads] Keep voice pauses under ~0.9 s in the first ~10 s; a hold >~1.5 s with nothing moving reads as a stall; ASR timestamps can drift ~0.4 s, so verify cuts against audio.
- [iart-motion-design/beat-sync-editing] frames_per_beat=(60/BPM)*fps; cut on 2/4/8-beat phrases, accents on the eighth grid; J-cut audio 4-12 f early, L-cut audio 12-24 f late, whip blend 6-10 f; pacing arc cut every 8-16 beats -> 1-2 at climax -> one long hold; speed ramp to ~25% over ~8 f with impact on the beat.
- [iart-motion-design/animation-principles] Durations: micro 100-200 ms, UI 200-400, hero 400-800, camera 800-2000; stagger 40-80 ms per item capped ~700 ms; anticipation 60-120 ms; follow-through settles 40-80 ms later.
- [iart-motion-design/shot-composition] 9:16 title-safe: top ~12-14%, bottom ~18-20%, sides ~6%; 16:9 ~5%; restack vertically rather than crop; parallax layers bg 0.2x / mid 0.6x / fg 1.2x.
- [iart-motion-design/color-motion] QuickTime applies an extra ~1.96 gamma, so never grade to QuickTime; tag Rec.709 on export; verify with a 50% grey patch (128 rising to 150+ means mismatch); interpolate gradients in OKLCH.
- [iart-motion-design/after-effects] H.264/MP4 cannot hold alpha (black fill); delivery H.264 ~10-16 Mbps 1080p, ~35-45 Mbps 4K; masters in ProRes 422 HQ/4444.
- [favstash-film-looks/capture-style] A style can be measured: cuts/min, 10th-90th percentile shot length, cuts in first 3 s, share of cuts landing on new lines, SFX hit level vs voice.
- [papercut-explainer/papercut-script] 75-95 words for 22-30 s with a new set/banner every 1.5-3 s, a 10-beat spine, stacks of exactly three, one honest limitation, CTA repeating the hook's key word.
- [papercut-explainer/papercut-hook] Frame-0 title 2-5 words (ideally a number), shares no words with the spoken line, held ~2.4 s; hook scene ends on an accelerating ~10-frame push into an impact.
- [erduo-broll-loop/broll-director] Semantic shot length ~5-12 s; shots >15 s need a written rationale.

- Hook beat grammar ~38-42 s: hook 0-3.4 s with frame 0 fully composed (payoff visible, no fade from black), setup, optional quiz pause ~2.5 s, 2-4 reveals each synced to a VO word, twist, then loop where last frame equals first. [hassancs91-faceless-shorts/make-short]
- End shorts on the payoff, not "comment below" CTAs; trim the tail so no dead air follows the payoff. [hassancs91-faceless-shorts/make-short]
- VO pacing: plan ~2.7 words/s for short VO windows (3.3 wps needed a 1.3x squeeze); ~2.3 wps (140 wpm) for explainers, 2.0 for technical lines; scene length = words/2.3 + ~0.4 s; silent visual beat needs at least 1.0 s. [make-short; iart-motion-skills/explainer-video]
- Caption spec: max 2 lines, 42 chars per line, on screen at least 1.0 s, gone before the next line starts. [iart-motion-skills/explainer-video]
- 9:16 safe zones: keep top 285 px and bottom 400 px clear, margins 80 px left/120 px right; body text at least 48 px (heditor: nothing important above y=270, bottom ~350 px and right ~120 px free). Phone text floor 28 px at 1080p. [maartenlouis-remotion-ads/remotion-ads; pycodebr-heditor/heditor; digitalsamba-agent-video-toolkit/video-design]
- No pause longer than 0.45 s after pause removal; check junctions on the clean voice, not the music mix. [pycodebr-heditor/heditor]
- Music about 21 dB under voice (median) and at least 12 dB under at p95 for organic reels; paid ads use a more present mix. [pycodebr-heditor/heditor]
- Paid-ad hook: frame 0 concrete and readable, title up to 6 words, first spoken word is the object/pain/question, voice at least 90% and 38+ words in the first 15 s. [pycodebr-heditor/heditor]
- Cut padding: keep 30-200 ms around cut edges with ~30 ms audio fades; never cut inside a word. [jaycheng-video-editing/chatgpt-short-video-editor]
- Pick a self-contained 30-70 s argument (hook, thesis, explanation, conclusion) when clipping from long talk. [pycodebr-heditor/heditor]
- Neighbouring colour fields should differ in lightness not just hue; hard cut between fields; one data accent; five type sizes (display 200-260, figure 112-132, title 64-72, label 32-36, note 28 at 1080p); tracking -0.03 to -0.05em; titles two lines max, about 32 chars/line. [digitalsamba-agent-video-toolkit/video-design]
- Delivery loudness -14 LUFS and -1.5 dBTP; YouTube turns quiet audio down, never up. [video_toolkit; zenstory-video-recap/video-recap]
- SFX library clips normalised to about -20 LUFS with -1.5 dBFS ceiling; transient-only clips need 3-5 dB more gain; ducking hides quiet cues, so audition voice-only vs. mixed. [hassancs91-faceless-shorts/suggest-sfx]
- B-roll overlay rhythm checks: warn when a cover graphic is shorter than 3 s or longer than 8 s, covers sit back-to-back, speaker-only stretch is long, or edit does not open/close on speaker; keep text 3% from edges; graphics lead audio by ~6 frames. [iart-motion-skills/talking-head-b-roll]
- Chart pacing: hold first frame 1-1.5 s, 0.3-0.6 s per data row, add 0.5-1 s dwell on key moment, hold final state 2-3 s. [iart-motion-skills/chart-animation]
- Text reveal timing: per-fragment 400-600 ms; stagger lines 60-100 ms, words 40-70 ms, chars 20-40 ms; cap total reveal near 800 ms. [iart-kinetic-typography/kinetic-typography]
- Lower third: name about 50-80 px tall at 1080p, role about half; deliver as WebM alpha or ProRes 4444. [iart-motion-skills/lower-thirds]
- Reference-analysis metrics worth measuring: cuts in first 3 s, first shot size, speech density (chars/s), median gap, gaps over 1 s, source compression ratio. [zenstory-video-recap/video-reference]
- Most supporting on-screen text should cut on rather than animate; vary durations by travel distance. [hughminhphan-motion-kit/motion-designer]
