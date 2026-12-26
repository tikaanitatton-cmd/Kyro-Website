---
name: editorial-cut-craft
description: Tool-agnostic video-editing craft rules, cut-sheet planning, and edit-review rubric for cut continuity, pacing, match cuts, speed ramps, J/L-cuts, sound bridges (whooshes, reverb tails, music drops), deadpan timing, launch hooks, and composite layering. Pairs as a craft companion with execution skills (HyperFrames, video-use, Remotion, cinetic-studio) and works standalone for DaVinci Resolve, Premiere, After Effects, or FFmpeg. Use when scripting a cut sheet, critiquing or fixing a rough cut, or diagnosing edits that feel flat, choppy, abrupt, AI-sterile, or dead on muted autoplay; do not use for routine rendering, transcoding, transcription, or simple trim-only requests.
---

# Editorial Cut Craft

## Core Principle: Carry Across the Cut

Never judge a shot in isolation. Evaluate **both sides of every cut** as one handoff:
- **Outgoing pull (A → cut):** What momentum, causal question, gaze vector, or audio build leaves shot A?
- **Incoming catch (cut → B):** What coordinate, vector, accent hue, sound tail, or visual answer catches it on frame 1 of shot B?

A cut earns its place when **motion, meaning, or sound** crosses the boundary continuously—or breaks deliberately for contrast (comedy, vacuum silence, climax hold).

*Timing baseline:* Frame counts assume **`24–30 fps`** (double them at `60 fps`); `ms` values are frame-rate invariant. Ranges tagged `(heuristic)` are starting defaults.

---

## Entry Modes & 4-Pass Operating Sequence

- **Plan (new edit/script):** Run **Passes 1 → 2 → 3 → 4**.
- **Fix (rough cut/audit):** Run **Pass 4** → **Symptom Triage** → write a **Fix Cut Sheet** (Pass 2/3) → re-run **Pass 4**.
- **Audit (pre-export gate):** Run **Pass 4** only; mark exempt rules `N/A (skip met)`.

1. **Pass 1 — Story, Macro Polarity & Audio Bed:** Lock one buying motivation (`R19`), muted 2s hook + causal beats (`R05`), macro light/dark polarity & VO retirement point (`R20`), through-lines/callbacks (`R23`), and the pre-cut audio bed with drop zones (`R13`, `R18`).
2. **Pass 2 — Cut Sheet & Motion/Audio Bridges:** Author the cut sheet *before* cutting or keyframing. Assign pacing (`R01`–`R04`, `R24`), camera/registration/speed/color bridges (`R06`–`R11`), J/L-cuts (`R17`), and layer stack (`R21`–`R22`). Resolve clashes via Rule Precedence.
3. **Pass 3 — Solo SFX, Layering & Texture:** Run Solo SFX Audit (`R12`), merge multi-cut whooshes into one Doppler arc (`R16`), lock pulse spacing + soften highs (`R14`), route music tails to overlapping reverb tracks (`R15`), duck VO (`R18`), and keep texture below crisp UI (`R21`).
4. **Pass 4 — Pre-Export Gate:** Verify every check (`PASS` or `N/A (skip met)`) using the AI proxies below; fix any `FAIL` before export.

### Cut-Sheet Schema
*(In Fix mode, prepend `Flaw` so each row reads `Time | Flaw | Out-Shot | Bridge Fix | In-Shot | Rule`.)*

| Time | Out-Shot | Bridge (Motion / Audio) | In-Shot | Hold / Rule |
|---|---|---|---|---|
| `00:00.0–02.0` | Silent headline + antique globe | Circle pin + muted visual proof | Centered blue avatar ad card | `2.0s` / `R05, R07` |
| `00:15.3–17.3` | Click → type → SERP (`0.33/0.60/0.67s`) | Key SFX + `1.2s` VO J-cut pre-lap | Archival speaker split card | `R01, R17` |
| `00:39.7–41.0` | `Enter` thud → glowing card | `0.5s` silence vacuum (`20ms` fade) + riser | Night billboard + brass drop | `R13, R06` |
| `00:49.2–50.6` | Postcard `04` zoom portal | Velocity ease into dark horizon | Hero 1-word `scale.` hold | `1.4s` / `R08, R24` |

---

## Rule Precedence & Tie-Breakers

1. **Surface glue vs decoration (`R06` vs `R21`):** Film burns/chromatic aberration bridge adjacent archival/AI plates *only*—never paste glitches/burns onto clean unrelated UI demos or talking-head cuts.
2. **Texture vs crisp UI layer order (`R21` vs `R22`):** Composite **bottom-to-top**: footage/AI plate → grain, aberration, FPS match, burns → **clean vector HUD/copy/counters/logos on top**. *Optical screen exception:* focal-locked macro DOF, glass sheen, and subtle LCD subpixels may live on in-world UI screens when the active control stays razor-sharp; standalone marketing copy and live counters stay strictly crisp above generative footage.
3. **Pacing precedence (`R01`–`R04`, `R24`):** *Hook (`0–5s`):* muted clarity (`R05`) + compression (`R01`) win. *Deadpan joke:* zero-linger dry cut (`R03`) beats hold (`R04`) and reverb (`R15`). *Emotional turn:* 1:1 breath (`R04`) beats compression (`R01`). *Climax beat:* stillness hold (`R24`) beats fast rhythm (`R01`/`R02`).
4. **Audio-edge precedence (`R15` vs `R03`/`R13`):** Overlapping reverb tails (`R15`) soften scene/music transitions. Dry cuts (`R03`) and drops (`R13`, including intentional `~0.4–0.6s` pre-drop digital silence vacuum) override tails on punchlines, resets, and pre-drop suction—always with a `10–30ms` anti-click fade in code/FFmpeg pipelines.
5. **Pulse grid vs music drop (`R14` vs `R13`):** Even auditory pulse (`R14`) governs *inside* rapid bursts; full music drop (`R13`) governs *between* acts.

---

## 1. Pacing & Story (`R01`–`R05`)

- **`R01` Action Compression & Accelerating Cadence:** Keep recognizable state changes (`start → contact → transform → result`), delete wait frames, and anchor hits with diegetic SFX. Use equal `~0.3–0.7s` (`9–21f @ 30fps`) *(heuristic)* shots, OR establish cleanly (`~1.5–2.0s`) then accelerate (`0.6s → 0.4s → 0.3s`) through repeating swaps / extend beats for text legibility.
  - *Why / Breaks:* State + sound beats jump time seamlessly; wait frames stall momentum and muted SFX feel floaty.
  - *Skip when:* The wait *is* the emotional point, teaching an unfamiliar step, or easing into a quiet reveal.
- **`R02` Peak-to-Beat Sync & Directional Momentum:** Slip clip in-points so the physical *impulse* (click, drop, turn, word lock) hits the transient (`±33–66ms` / `±1–2f @ 30fps`) *(heuristic)*, not just the splice. Match exit/entry vectors with a pre-lapped whoosh (`100–200ms` / `3–6f @ 30fps`). Avoid >`30s` of monotonous same-tempo beat-popping (continuous groove >`30s` works when shot scale, density, or act shifts break fatigue).
  - *Why / Breaks:* Vector + transient fuse into weight; off-beat action or flipped directions feel like a jarring slideshow.
  - *Skip when:* Natural dialogue/dramatic reactions would feel staged.
- **`R03` Deadpan Zero-Linger Cut:** Earnest setup + supportive score → mute or steeply duck music on the turn → straight delivery → hard-cut on the last funny syllable (zero smirk, pause, or cartoon SFX) into the next beat. *Code/FFmpeg:* "dry cut" = no reverb tail; keep a `10–30ms` anti-click fade (`references/tool-adapters.md`).
  - *Why / Breaks:* Comedy needs contrast + compression; lingering telegraphs the gag and music blurs the turn.
  - *Skip when:* Another person's held cringe/blank reaction *is* the punchline.
- **`R04` Emotional 1:1 Breath Hold:** Follow Murch's hierarchy (**Emotion 51%** > Story 23% > Rhythm 10% > Eye-trace 7% > 2D 5% > 3D 4%). Keep real-time pauses (`~1.5–4.0s`) *(heuristic)* only when face, breath, or posture shifts; bridge room tone + soft score under the scene exit.
  - *Why / Breaks:* Unedited real time signals honesty; jump-cutting genuine feeling turns weight into recap.
  - *Skip when:* Filler air ("um...") or a `0–5s` hook before viewers care.
- **`R05` Causal Feature Beats & Muted 2s Feed Hook:** "Beats, not cuts"—chain demo features by cause-and-effect so Feature A creates friction Feature B resolves into Beat C (e.g., loud song → voice-lower → stakes payoff; zero cuts needed when causal beats pull forward). Lead demos with a setup question (corner PIP *only* in host demos without occluding UI; cursor-led macro framing for non-host spots). Keep copy in a central safe zone (`~70%` width) and verify `0–2s` muted at `360–420px`.
  - *Why / Breaks:* Causal beats drive retention organically without choppy edits, and muted framing stops silent-autoplay scrolls.
  - *Skip when:* Viewers requested a raw unframed screen recording.

## 2. Motion, Optics & Visual Focus (`R06`–`R11`)

- **`R06` Camera Direction & UI↔World Zoom Portals:** Motivate cuts along gaze, cursor glide, push/pull vectors, or UI↔world zoom portals (logo → UI row → glowing card → billboard → orbital frame) paired with physical SFX. Strip template glitches/RGB splits on static unrelated shots; if removing the preset leaves no shared vector, use a hard cut.
  - *Why / Breaks:* Eyes track physical momentum; decorative presets read as amateur clutter over dead footage.
  - *Skip when:* A clean hard cut carries rhythm, or consecutive moves drown each other.
- **`R07` Geometric Match-Cut Registration:** Pin outgoing and incoming shapes (globe → avatar circle, pinned prompt box across app swaps, locked headline slot) to the exact same screen coordinate and scale. Keep rotation margin and bridge `33–133ms` (`1–4f @ 30fps`) rapid swaps with 180° shutter motion blur.
  - *Why / Breaks:* Foveal lock sells one morphing object; slight center drift snaps it into a sloppy jump.
  - *Skip when:* Trick geometry distracts from dialogue/emotion or framing clips corners.
- **`R08` Velocity & Legibility Speed Ramps:** Ramp *up* into cut boundaries (carrying motion blur) and catch velocity on frame 1 before easing down—AND decelerate whenever on-screen words need reading. Build steep-flat-steep from two halves: steep-in entry (`cubic-bezier(0.0, 0.8, 0.37, 0.97)`) → flat plateau → mirrored exit half (`cubic-bezier(0.63, 0.03, 1.00, 0.2)`). Pre-interpolate live-action slow-mo (RIFE `119.88fps`); vector/3D/HTML keyframes need no RIFE at `30fps`.
  - *Why / Breaks:* Velocity phrasing carries groove while plateaus protect reading; dead stops or low-FPS live slow-mo stutter.
  - *Skip when:* Real-time speech pacing matters or clean live slow-mo isn't available.
- **`R09` 3-Frame Off-White Flash & Brand Micro-Stings:** On dark high-energy shifts, place an off-white `#F5F2EB` *(heuristic, never `#FFFFFF`)* **3-visible-frame / `~100ms`** envelope (`f-2: 0% → f-1: ~25–40% → cut f0: 80–90% → f+1: ~25–40% → f+2: 0%` @ `24–30fps`; double frames @ `60fps`). Alternative for clean act punctuation: `200–270ms` (`6–8f @ 30fps`) solid brand-color logo micro-sting.
  - *Why / Breaks:* Soft 3f halation avoids strobe fatigue; `0% → 85% → 0%` is only 1 frame, and `#FFFFFF` >`100ms` (`3f`) blinds viewers.
  - *Skip when:* Continuity cuts, bright daylight, calm pacing, or photosensitivity safety apply.
- **`R10` Invariant-Lock Comparisons & Form Morphs:** Isolate visual change by locking *either* camera projection, framing, aspect ratio, palette, and clean background (before/after delta with silhouette-confined texture) *or* material/palette identity across shape morphs (strips → sphere → map).
  - *Why / Breaks:* One locked axis makes change instantly legible; shifting both camera and material reads as unrelated shots.
  - *Skip when:* Dramatic scale/angle shift *is* the reveal.
- **`R11` Subtractive Color Hierarchy:** Pull base saturation/vibrance slightly down so **1–2 accent hues** guide the eye across cuts (bridge the hue A→B or drop it into the primed eye-line). Grade via NLE (`Color Boost = -2`), FFmpeg `eq`, or `npx hyperframes media-treatment` — **never CSS `saturate()` on footage** (`references/tool-adapters.md`).
  - *Why / Breaks:* Subtraction creates instant focus; uniform max saturation makes backgrounds fight subjects.
  - *Skip when:* All-over pop color is the art direction, or log footage already lacks saturation.

## 3. Sound Design & Audio Bridges (`R12`–`R18`)

- **`R12` Solo SFX Architecture:** Mute music + VO and audit `0–30s` with SFX only across four roles: **risers** (anticipation), **whooshes** (motion), **impacts** (arrival), **clicks/foley** (UI/texture). Pre-lap risers/whooshes before cuts; let impacts decay beneath incoming motion.
  - *Why / Breaks:* Music masks mistimed edits; if the timeline dies muted of music, SFX lack weight.
  - *Skip when:* Quiet naturalistic dialogue scenes, or before picture lock.
- **`R13` Full Music Drops & Pre-Drop Vacuum Silence:** Drop music completely on rich diegetic sound so the next cue hits twice as hard. In rhythmic/motion spots, an intentional **`~0.4–0.6s` (`0.3–0.8s`) digital silence vacuum** before a major hit creates strong suction—apply `10–30ms` anti-click fades at audio cut edges (`references/tool-adapters.md`).
  - *Why / Breaks:* Silence resets attention; an unbroken waveform brick flattens dynamics.
  - *Skip when:* Unmotivated dead air >`1s` in live-action dialogue, or a micro-spot cannot break groove.
- **`R14` Auditory Pulse Grid Over Uneven Cuts:** In rapid rhythmic montages, a `1f` (`16–33ms`) cut shortfall is invisible visually but trips the ear. Shift the final tick `1f` to preserve identical auditory spacing, and gently roll off highs (`~4–8 kHz` LPF/shelf *(heuristic)*) to prevent fatigue.
  - *Why / Breaks:* Hearing resolves rhythmic micro-errors far more strictly than vision resolves `1f` cut deltas.
  - *Skip when:* Tight close-up impacts (clap, lip contact) expose `33–66ms` (`1–2f`) desync.
- **`R15` Overlapping Track-Level Reverb Tails:** Split *only* the ending fragment of a music cue onto a dedicated reverb bus/track extending `1.5–3.0s` past the visual cut so the body stays dry while the tail rings over shot B. **Code-agent warning:** FFmpeg per-segment concat, HyperFrames `[start, start+duration)`, and Remotion `<Sequence>` clip tails unless routed to an overlapping padded audio track (`references/tool-adapters.md`).
  - *Why / Breaks:* Overlapping tracks stay live past cuts; clip-level reverb truncates into an audible harsh cutoff.
  - *Skip when:* Dry slam-cuts (`R03`, `R13`) or incoming dialogue that reverb would muddy.
- **`R16` Continuous Multi-Cut Doppler Arc:** Group sub-heavy cinematic whooshes on a dedicated track, audition solo, pre-lap `100–200ms` (`3–6f @ 30fps`) *(heuristic)*, and align peak to motion apex. Across a 2–3 cut pass-by, lay **one unbroken rise→peak→decay arc** instead of restarting a whoosh per cut.
  - *Why / Breaks:* One arc fuses 3 cuts into one physical trajectory; per-cut restarts chop continuity.
  - *Skip when:* Static or intentionally jump-cut shots.
- **`R17` J-Cuts & L-Cuts (Spoken Continuity):** Lead visual cuts with incoming VO/dialogue (**J-cut**, `~0.5–1.5s` pre-lap before speaker/topic reveal) or trail outgoing speech over incoming B-roll (**L-cut**, `~0.5–1.5s`) to glide across topic shifts.
  - *Why / Breaks:* Overlapping voice and picture hides splices and primes curiosity before the new shot lands.
  - *Skip when:* Synchronized audio+video slam-cuts are required for shock or deadpan punch (`R03`).
- **`R18` VO-vs-Copy Counterpoint & Routine VO Ducking:** Duck music **`-5` to `-8 dB`** routinely under VO. Divide labor: on-screen copy punches the hook, contrast, or 2-tier emphasis (upright neutral + italic/accent payoff word held `~1.0–1.5s`) rather than verbatim subtitles.
  - *Why / Breaks:* Loud music buries voice, and verbatim subtitles waste visual bandwidth.
  - *Skip when:* Accessibility/caption compliance requires full verbatim subtitles.

## 4. Launch Scripts, Macro Structure & Composite Craft (`R19`–`R24`)

- **`R19` Single Buying Motivation & Concrete Metaphor:** Write "simple and technical"—short lines a stranger gets in `0.5s`, using selective ICP jargon only for credibility. Anchor on **one motivation** (*relief from suffering* or *substantive facts*) and one tension→resolution metaphor mirrored in the post tagline.
  - *Why / Breaks:* Cognitive fluency wins distracted scrolls; buzzword docs copy triggers instant skips.
  - *Skip when:* Opted-in API/changelog deep dives where specs should lead.
- **`R20` Macro Act & Luminance Polarity:** Sculpt `45–60s` films across contrasting acts—e.g., light paper/editorial acts inverting into a dark spectacle climax before returning to a clean close. Know when to **retire VO** and let pure visuals + copy + music/SFX carry proof and climax.
  - *Why / Breaks:* Polarity prevents fatigue and signals escalation; wall-to-wall VO suffocates rhythmic payoff.
  - *Skip when:* Single-scene `<15s` clips or continuous talking-head explainers.
- **`R21` Tactile Texture & AI Archival Sandwich:** Alternate digital precision with physical weight (printed/scanned posts, torn headlines, archival clips, tactile macros). Sandwich generative AI clips between real/archival plates with grain, aberration, FPS match, burns, and dense SFX *strictly below* crisp UI/copy (Precedence #2).
  - *Why / Breaks:* Imperfection signals human craft; back-to-back clean AI plates scream sterile "AI slop."
  - *Skip when:* Texture obscures tiny code/digits or clinical hardware minimalism is required.
- **`R22` Separate Generative Footage from Crisp UI/Counters:** Render AI/3D plates 100% clean (zero baked text/logos/numbers); composite headlines, live metrics, and logos on locked vector overlays. *Optical screen exception:* focal-locked macro DOF, glass glare, and subtle LCD subpixels are allowed on in-world UI screens when the active control stays sharp.
  - *Why / Breaks:* Locked vectors stabilize kinetic cuts and keep metrics editable; AI text warps and shimmers.
  - *Skip when:* A graphic must be physically occluded/refracted inside a 3D/live scene (track explicitly).
- **`R23` Through-Lines & Structural Callbacks:** Pre-lock audio bed, grade, aspect ratio, typography code, and SFX density before polishing. Plant `1–2` recurring visual motifs early and echo them at the close with reframed meaning; over-source B-roll for live/archival edits.
  - *Why / Breaks:* Shared through-lines and callbacks glue swings into one film instead of a loose reel.
  - *Skip when:* Literal rapid proof or tight turnaround precludes motif callbacks or deep sourcing.
- **`R24` Climax Stillness / Negative-Space Hold:** Strip clutter to maximal negative space (pure-black card OR simplified live-motion horizon) for the single biggest proof point—numeric milestone (`$2B`, `~1.5–3.0s`) OR 1-word hero verb (`scale.`, `~1.2–1.5s`)—before releasing into the logo/CTA close. Music may drop (`R13`) or ride through if an earlier vacuum already created the trough.
  - *Why / Breaks:* Negative space magnifies magnitude; flashing climax payoffs at montage speed buries them.
  - *Skip when:* Routine non-climax stats, or unintentionally dead audio underneath.

---

## Symptom → Rule Triage Index

| Symptom in Edit | Rules & Immediate Move |
|---|---|
| Montage feels slow or bloated | `R01` — Compress to `0.3–0.7s` state hits or establish-then-accelerate |
| Beat-cut edit feels like a slideshow | `R02` — Slip action impulse onto beat (`±33–66ms`) + match motion vector |
| Dry joke lands awkwardly / feels corny | `R03` — Duck/mute music, deadpan, cut on last syllable (`10–30ms` fade) |
| Emotional turn feels hollow or rushed | `R04` — Hold 1:1 breath/shift (`1.5–4s`) + bridge room tone & soft score |
| Demo feels bolted on or dies muted | `R05`, `R19` — Causal feature chain + central safe-zone `0–2s` muted hook |
| Flashy glitch or whip feels cheap | `R06` — Follow gaze/cursor/UI-portal vector or revert to clean hard cut |
| Match cut jumps / speed ramp stutters | `R07`, `R08` — Pin match coords + 2-half curve (RIFE for live-action only) |
| Flash strobes / messy morph / busy color | `R09`, `R10`, `R11` — `~100ms` (3f) `#F5F2EB` or `200–270ms` (6–8f) sting, lock invariant, pull base sat |
| Edit dies without music / nonstop wallpaper | `R12`, `R13` — Solo SFX 4-stem audit; drop music on diegetic audio or `0.5s` vacuum |
| Click montage trips / harsh music cutoff | `R14`, `R15` — Shift final tick `1f` (`16–33ms`) + LPF; route ending tail to overlapping reverb track |
| Multi-cut pass-by resets / choppy VO cuts | `R16`, `R17`, `R18` — One Doppler arc; `0.5–1.5s` J/L-cut; duck music `-5..-8 dB` |
| Spot drags at 45s / screams "AI slop" | `R20`, `R21`, `R22` — Invert act polarity + retire VO; archival sandwich under vector HUD |
| Loose highlight reel / buried climax stat | `R23`, `R24` — Lock through-lines + opening callback; hold `1.2–3.0s` negative-space beat |

---

## Pass 4: Pre-Export Review Gate

Every item must resolve to **PASS** or **N/A (skip met)**; any **FAIL** loops back to Pass 2/3:

- [ ] **Hook, motivation & muted 2s feed (`R05`, `R19`):** Plain-English `0.5s` promise + causal flow; `0–2s` reads muted at `360–420px` in central safe zone.
- [ ] **Macro polarity & callbacks (`R20`, `R23`):** Intentional light/dark or energy shifts across acts; consistent through-lines and opening motif callback.
- [ ] **Compression, velocity, vectors & registration (`R01`, `R02`, `R06`–`R08`):** Dead wait frames cut (or cadence intentionally accelerating); action peaks align to beats (`±33–66ms`), no accidental vector ping-pong, pinned match coords hold, speed ramps slow for reading without live-action stutter.
- [ ] **Flash, stings, invariants & color (`R09`–`R11`):** Flashes `~100ms` (3f @ 30fps) `#F5F2EB` at `80–90%` peak (or `200–270ms` brand stings); invariants hold; 1–2 accent hues dominate without CSS `saturate()` on footage.
- [ ] **Solo SFX, drops, tails, grid & arcs (`R12`–`R16`):** `0–30s` holds SFX-only; deliberate drop or `0.4–0.6s` vacuum; `10–30ms` anti-click fades; overlapping reverb tails unclipped; quantized ticks + softened highs; one Doppler arc per pass-by.
- [ ] **Voice continuity & timing (`R17`, `R18`, `R03`, `R04`):** J/L-cuts bridge shifts; `-5..-8 dB` VO ducking; copy punches vs parroting; zero deadpan linger; real emotional breaths kept.
- [ ] **Layer stack, legibility & climax hold (`R21`, `R22`, `R24`):** Texture/burns strictly below crisp vector UI/counters (optical UI screens focal-locked); zero AI-warped text; climax holds `1.2–3.0s` (`≥ word_count/3.5 + 0.6s`).

### Programmatic AI Verification Proxies *(exact `ffmpeg` recipes in `references/tool-adapters.md`)*
1. **Muted 360px contact-sheet test:** Extract `0.0s–2.0s` every `0.5s`, downscale to `380px` wide in one strip, and verify silent story clarity.
2. **Solo-SFX waveform / RMS audit:** Inspect SFX-only stem or run `ffmpeg silencedetect` + `ebur128` to verify drops (`R13`), `-5..-8 dB` ducking (`R18`), and unclipped tails (`R15`).
3. **Peak-to-beat `ms` check:** Compare audio transient peaks against motion apex timestamps (`±33–66ms`, `R02`) and check hold times (`≥ word_count/3.5 + 0.6s`).
4. **Layer z-order & contrast check:** Verify DOM/timeline z-stacking (texture below UI/copy) and inspect a `64px` downscaled thumbnail to confirm 1–2 accent hues dominate (`R11`).

---

## References (Load Only When Needed)
- **`references/tool-adapters.md`** — Read when implementing tricky rules in **HyperFrames**, **Remotion**, **FFmpeg / `video-use`**, or **NLEs (Premiere/DaVinci/AE)** (overlapping reverb bus, grading without CSS filters, anti-click fades, 2-half speed ramps, 3f flash keyframes, layer stack, and `ffmpeg` audit commands).
- **`references/sources.md`** — Read only when auditing provenance, checking creator timestamps/URLs across all 22 inspected links, or reviewing the 57.5s GetHookd live-film benchmark.
