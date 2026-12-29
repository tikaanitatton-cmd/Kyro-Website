# Video editing slash commands

58 commands in 11 groups. Install: `mkdir -p ~/.claude/commands && cp commands/*.md ~/.claude/commands/` (or `<project>/.claude/commands/`). Run as `/command-name arguments`. Each command's file lists the skills it leans on (install the core pack first: `../core-install`).

## 1. Plan and intake

| Command | What it does | Arguments |
|---|---|---|
| `/edit-brief` | Ask the intake questions and write a one-page edit brief | `[footage folder or project name]` |
| `/edit-plan` | Turn a brief plus transcript into a story outline and edit plan | `[brief.md and transcript path]` |
| `/edit-checklist` | Run the universal pre-export checklist on a draft | `[draft video]` |

## 2. Ingest and analysis

| Command | What it does | Arguments |
|---|---|---|
| `/probe` | Probe media files and flag problems (VFR, rotation, odd codecs) | `[file or folder]` |
| `/contact-sheet` | Make contact sheets so you can see the footage | `[file] [seconds per tile, default 5]` |
| `/transcribe` | Word-level local transcript (JSON + SRT), reused by every later step | `[file] [language]` |
| `/scene-detect` | List scene changes and silences with timecodes | `[file]` |
| `/find-retakes` | Group retakes and propose the best take of each line | `[transcript path]` |
| `/proxy` | Make half-size proxies and a draft render for fast review | `[file] [fps]` |

## 3. Rough cut and pacing

| Command | What it does | Arguments |
|---|---|---|
| `/rough-cut` | Transcript-driven rough cut as an edit decision list | `[transcript path] [plan.md]` |
| `/cut-silence` | Remove dead air with safe thresholds | `[file] [aggressiveness: light|normal|tight]` |
| `/remove-fillers` | Find filler words and false starts (review-gated) | `[transcript path]` |
| `/tighten` | Pacing pass against shot-length targets | `[draft video] [long|short]` |
| `/hide-jump-cuts` | Rotate punch-ins, cutaways and dissolves to hide jump cuts | `[draft video]` |
| `/jl-cuts` | Add J and L cuts so dialogue flows across shots | `[draft video]` |
| `/broll-plan` | Plan B-roll against the words it illustrates | `[transcript path] [available footage folder]` |
| `/multicam` | Plan and cut multicam by speaker change | `[camera files] [sync method]` |
| `/chapters` | YouTube chapters from a transcript | `[transcript path]` |

## 4. Audio

| Command | What it does | Arguments |
|---|---|---|
| `/audio-diagnose` | Measure loudness, noise floor, clipping and problems | `[file]` |
| `/audio-clean` | Voice clean-up chain (high-pass, denoise, dereverb) | `[file] [strength: light|normal]` |
| `/loudnorm` | Two-pass loudness normalisation to a platform target | `[file] [youtube|social|podcast]` |
| `/duck-music` | Duck music under speech | `[video] [music file]` |
| `/sfx-pass` | Place sound effects only where they help | `[video] [style: light|punchy]` |
| `/room-tone` | Fill gaps and joins with room tone | `[file]` |

## 5. Captions and accessibility

| Command | What it does | Arguments |
|---|---|---|
| `/captions` | Burn in animated word-level captions | `[video] [transcript.json] [style]` |
| `/srt` | Export clean SRT/VTT sidecars and check the limits | `[transcript path] [vertical|landscape]` |
| `/caption-check` | Proofread captions against the audio | `[srt or transcript]` |
| `/safe-zone` | Check text and faces against vertical safe zones | `[1080x1920 video]` |

## 6. Short-form (Reels, TikTok, Shorts, ads)

| Command | What it does | Arguments |
|---|---|---|
| `/hook-lab` | Write and rank hooks for a short | `[topic or footage] [number of variants, default 5]` |
| `/shorts-from-long` | Mine short clips from a long video | `[long video] [transcript path] [count]` |
| `/reel-edit` | Full short-form edit from raw footage | `[footage folder] [idea]` |
| `/loop-ending` | Make a seamless loop or a strong last two seconds | `[draft video]` |
| `/ugc-ads` | Build an ad test matrix (hooks x bodies x CTAs) | `[product/service] [facts supplied by client]` |
| `/reframe-vertical` | Reframe landscape footage to 9:16 | `[video] [subject to follow]` |
| `/beat-sync` | Cut on the beat of a track | `[audio track] [footage folder]` |

## 7. Long-form (YouTube, podcast, tutorial)

| Command | What it does | Arguments |
|---|---|---|
| `/yt-package` | Title, thumbnail promise, description and chapters | `[topic] [transcript path]` |
| `/rehook` | Find and write retention re-hooks | `[draft video] [analytics if any]` |
| `/podcast-edit` | Podcast or interview edit workflow | `[raw recording(s)]` |
| `/tutorial-edit` | Screen-recording tutorial edit | `[screen recording] [voiceover]` |
| `/video-essay` | Structure and edit a video essay or documentary | `[script or transcript]` |

## 8. Colour and finishing

| Command | What it does | Arguments |
|---|---|---|
| `/color-match` | Match shots and cameras, then add one restrained look | `[footage]` |
| `/stabilize` | Stabilise shaky clips within a crop budget | `[clip] [max crop %]` |
| `/speed-ramp` | Speed ramps and slow motion | `[clip] [moments]` |
| `/finish-pass` | Final polish pass before export | `[draft video]` |

## 9. Motion graphics and video from scratch

| Command | What it does | Arguments |
|---|---|---|
| `/lower-third` | Animated name/title lower third | `[name] [title] [brand colours]` |
| `/title-card` | Title or end card with a single call to action | `[text] [brand]` |
| `/html-video` | Build a deterministic HTML/JS video scene and render it | `[idea] [duration] [format]` |
| `/3d-ad` | Build or render a 3D product/car ad | `[subject] [soundtrack]` |
| `/soundtrack-first` | Build the whole video around a soundtrack | `[audio file]` |
| `/photo-to-video` | Turn still photos into a video with real motion | `[photos folder] [length]` |

## 10. Delivery and QA

| Command | What it does | Arguments |
|---|---|---|
| `/export` | Export with the right preset for a platform | `[video] [youtube|reels|tiktok|shorts|web]` |
| `/qa` | Automated QA: black frames, freezes, loudness, specs | `[video]` |
| `/compress` | Shrink a file to a size cap without wrecking it | `[video] [max MB]` |
| `/versions` | Version outputs and write a changelog | `[project folder]` |
| `/thumbnail` | Pick the thumbnail frame and write the brief | `[video] [promise]` |
| `/publish-checklist` | Pre-publish checklist (never publish without approval) | `[video]` |

## 11. Safety, rights and ethics

| Command | What it does | Arguments |
|---|---|---|
| `/ethics-check` | Check edits for deception, privacy and disclosure problems | `[draft video]` |
| `/rights-check` | Audit music, footage and fonts for licence problems | `[project folder]` |

## External command

| Command | What it does | Source |
|---|---|---|
| `/aroll-davinci` | Whisper transcript, keep/drop analysis, DaVinci Resolve timeline plus SRT | `commands/external/aroll-davinci.md` (DayadaUP, MIT) |
