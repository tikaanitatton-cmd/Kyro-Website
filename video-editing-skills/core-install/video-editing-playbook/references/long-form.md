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
