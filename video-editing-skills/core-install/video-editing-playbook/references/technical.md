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
