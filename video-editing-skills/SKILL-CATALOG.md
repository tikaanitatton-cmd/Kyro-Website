# Skill catalog

446 skills from 71 repositories, bundled in `skills/<source-folder>/<skill>/SKILL.md`. Tier = core (start here), useful, niche, unrated (not individually reviewed; description only).


## Orchestrators & pipelines (47)

- **ghost-editor** [core] (kurbaitaev/ghost-editor, MIT): Very deep raw-phone-take → styled reel system: take selection, pause trimming, word-timed captions, 21 named style recipes, B-roll rules, many hard-won QA rules. _Needs: ffmpeg, HyperFrames (Node), whisper (mlx or CPU), mediapipe/opencv, Gemini API key (B-roll checks, frames sent to Google), optional ElevenLabs key, Zernio for posting; Opus-class model; macOS-leaning_  
  Path: `skills/kurbaitaev-ghost-editor/ghost-editor`
- **make-a-video** [core] (nateherkai/herk-edit-kit, MIT): Gated beginner workflow (interview → BRIEF.md → STORYBOARD.md → build → lint/preview → frame verification → final) with composition scaffold and checklists. _Needs: hyperframes toolchain; MOTION_PHILOSOPHY.md (external, optional)_  
  Path: `skills/nateherk-edit-kit/make-a-video`
- **showtime** [core] (FavioVazquez/showtime, MIT): Full video director skill: staged pipeline (understand, plan, first look, build, QA with LUFS/true-peak, deliver) covering footage cleanup (ums/silences), captions, vertical reframes, voice-over, music, and generated promos, with many topic guides. _Needs: Python 3.8+ or uv, Node 20+, ffmpeg; one-time `showtime setup` downloads local tools/models_  
  Path: `skills/faviovazquez-showtime/showtime`
- **video-studio-core** [core] (Viprasol-Tech/claude-video-editing-skills, MIT): The engine + editor-brain: auto-cut, reframe, grade, overlays, mix, deliver, QC; plan.json schema, motion/colour/audio references. _Needs: Python, ffmpeg, faster-whisper, playwright+chromium, mediapipe/opencv; model downloads_  
  Path: `skills/viprasol-video-studio/video-studio-core`
- **boring-tools** [useful] (brookejlacey/boring-tools, MIT): "Edit as text" toolkit (cuts.tsv, rebuild.sh) with strict measure-don't-guess rules and a great list of paid-for ffmpeg/vision failure modes; short on short-form-specific craft numbers. _Needs: ffmpeg, whisper, python (opencv, torch models via download-models.py), Pillow_  
  Path: `skills/brookejlacey-boring-tools/boring-tools`
- **edit-video** [useful] (nateherkai/herk-edit-kit, MIT): Orchestrator that chains transcription, silence, mistakes, beat sheet, HyperFrames render and VERIFY.md; mostly pointers to other skills in the kit _Needs: whole nateherk kit, Node, ElevenLabs/Whisper, HyperFrames_  
  Path: `skills/nateherk-edit-kit/edit-video`
- **erduo-broll-loop-engineering** [useful] (erduo1998-cell/erduo-broll-loop-engineering, MIT): Parent workflow that turns an SRT plus design brief into editable B-roll via an independent Director, chapter creators and visual review in fresh contexts. _Needs: Node, HyperFrames, ffmpeg/ffprobe, multi-agent host; optional Pexels search or media generation_  
  Path: `skills/erduo-broll-loop/erduo-broll-loop-engineering`
- **targeted-tweak** [useful] (vidmoat/skills, Apache-2.0): The scalpel discipline for small edits, repairs and undo. _Needs: none_  
  Path: `skills/vidmoat/targeted-tweak`
- **versions-review** [useful] (Viprasol-Tech/claude-video-editing-skills, MIT): Post-house version and notes workflow. _Needs: video-studio-core, Pillow_  
  Path: `skills/viprasol-video-studio/versions-review`
- **video-director** [useful] (Viprasol-Tech/claude-video-editing-skills, MIT): Footage-reading router that picks genre/skin/format and runs the pipeline. _Needs: core + genre skills_  
  Path: `skills/viprasol-video-studio/video-director`
- **video-pipeline** [useful] (mg-studio-india/video-editing-skill, MIT): End-to-end approval-gated edit pipeline with cleaned audio, tight cut and sourced graphics; Hinglish-centric defaults. _Needs: local engine + venv, ffmpeg, whisper.cpp, DeepFilterNet, HyperFrames CLI/catalog_  
  Path: `skills/mg-studio-pipeline/video-pipeline`
- **video-recap** [useful] (zenstory-ai/video-recap-skills, MIT): Four-layer recap/montage/dialogue-fastcut/commentary editor around a timeline.json contract with local probe/transcribe/render/check tools, 3-second hook rule, -14 LUFS/-1.5 dBTP render and CapCut-draft export. _Needs: Python, ffmpeg, optional cloud ASR/TTS, optional Jianying draft export_  
  Path: `skills/zenstory-video-recap/video-recap`
- **video-researcher** [useful] (mg-studio-india/video-editing-skill, MIT): Sourced fact-finding that ties every on-screen number/claim to a URL and a speech segment; scaffold script is local-only. _Needs: web search; video-pipeline workspace_  
  Path: `skills/mg-studio-pipeline/video-researcher`
- **video_toolkit** [useful] (digitalsamba/agent-video-toolkit, MIT): Unattended brief-to-MP4 explainer pipeline (scene spec, voiceover, images, clips, captions, QC at -14 LUFS, 9:16 cut-downs, highlight reels from transcripts) with cost estimates before spending. _Needs: uv, ffmpeg, Node, ElevenLabs and other generation API keys (paid services), optional cloud-hosted output URL, Blender for idents_  
  Path: `skills/digitalsamba-agent-video-toolkit/video_toolkit`
- **ai_transition_editing_skill** [niche] (FireRedTeam/FireRed-OpenStoryline, Apache-2.0): Joins clips with AI-generated transitions (N clips yields N-1 generated transitions) and warns about the cost before running; no subtitles or voice-over. _Needs: OpenStoryline stack, paid generation service_  
  Path: `skills/firered-openstoryline/ai_transition_editing_skill`
- **broll-assets** [niche] (erduo1998-cell/erduo-broll-loop-engineering, MIT): Freezes shared media, fonts, licences and derivatives for a B-roll production while keeping per-shot routes (provided/search/generate/mixed) open. _Needs: optional Pexels search / generation (external services)_  
  Path: `skills/erduo-broll-loop/broll-assets`
- **broll-hybrid-integrate** [niche] (erduo1998-cell/erduo-broll-loop-engineering, MIT): Legacy read-only checker for pre-v0.9 hybrid B-roll integration records; never used in new productions. _Needs: nothing new (reads old project files)_  
  Path: `skills/erduo-broll-loop/broll-hybrid-integrate`
- **broll-hybrid-render** [niche] (erduo1998-cell/erduo-broll-loop-engineering, MIT): Legacy read-only verifier for old hybrid render/delivery records. _Needs: nothing new_  
  Path: `skills/erduo-broll-loop/broll-hybrid-render`
- **broll-master-integrate** [niche] (erduo1998-cell/erduo-broll-loop-engineering, MIT): Legacy read-only verifier for old HyperFrames integrator records. _Needs: nothing new_  
  Path: `skills/erduo-broll-loop/broll-master-integrate`
- **broll-onboarding** [niche] (erduo1998-cell/erduo-broll-loop-engineering, MIT): Diagnoses and, with explicit authorization, repairs machine/tool readiness for the B-roll pipeline only when cached first-run evidence is missing. _Needs: Node, HyperFrames/Remotion toolchain, preflight scripts_  
  Path: `skills/erduo-broll-loop/broll-onboarding`
- **broll-remotion-integrate** [niche] (erduo1998-cell/erduo-broll-loop-engineering, MIT): Legacy read-only checker for pre-v0.9 Remotion integration records. _Needs: nothing new_  
  Path: `skills/erduo-broll-loop/broll-remotion-integrate`
- **broll-remotion-render** [niche] (erduo1998-cell/erduo-broll-loop-engineering, MIT): Legacy read-only verifier for old Remotion render/delivery records. _Needs: nothing new_  
  Path: `skills/erduo-broll-loop/broll-remotion-render`
- **broll-render** [niche] (erduo1998-cell/erduo-broll-loop-engineering, MIT): Legacy read-only verifier for pre-v0.9 HyperFrames render/delivery records. _Needs: nothing new_  
  Path: `skills/erduo-broll-loop/broll-render`
- **broll-runtime-plan** [niche] (erduo1998-cell/erduo-broll-loop-engineering, MIT): Legacy read-only verifier for old runtime-plan handoffs; v1 uses a script instead. _Needs: nothing new_  
  Path: `skills/erduo-broll-loop/broll-runtime-plan`
- **claude-edit** [niche] (ctskool/claude-edit, MIT): One creator's local OBS editor orchestrator (cut-listen gate, player notes, sound, exports); process ideas (approval gates, preflight) useful but personal _Needs: ctskool/claude-edit checkout (tools/*.py not included), Python venv, Windows+NVIDIA GPU preferred, HyperFrames 0.9.13, Codex CLI for image/review_  
  Path: `skills/ctskool-claude-edit/claude-edit`
- **claude-edit-v3** [niche] (ctskool/claude-edit, MIT): Thin Codex-side launcher pointing at the same checkout; redundant with claude-edit _Needs: same checkout, Codex_  
  Path: `skills/ctskool-claude-edit/claude-edit-v3`
- **create_profile_style_skill** [niche] (FireRedTeam/FireRed-OpenStoryline, Apache-2.0): Meta-skill that interviews the user about their editing habits (pacing, SFX density, captions, LUTs) and writes them into a new reusable style skill file. _Needs: OpenStoryline agent (.storyline/skills directory)_  
  Path: `skills/firered-openstoryline/create_profile_style_skill`
- **default_editing_workflow_skill** [niche] (FireRedTeam/FireRed-OpenStoryline, Apache-2.0): Generic vlog workflow for OpenStoryline: load media, split shots, caption clips, filter, group, script, voice-over, BGM, timeline, render. _Needs: OpenStoryline MCP stack, LLM/TTS API keys_  
  Path: `skills/firered-openstoryline/default_editing_workflow_skill`
- **general-edit** [niche] (vidmoat/skills, Apache-2.0): Generic plan→build→check procedure with a few gotchas; very thin. _Needs: Vidmoat_  
  Path: `skills/vidmoat/general-edit`
- **media-sourcing** [niche] (vidmoat/skills, Apache-2.0): Media-library, stock and generation order, plus a paid-generation warning. _Needs: Vidmoat platform, credits_  
  Path: `skills/vidmoat/media-sourcing`
- **openstoryline-use** [niche] (FireRedTeam/FireRed-OpenStoryline, Apache-2.0): Runbook for starting a local OpenStoryline MCP + FastAPI server, creating sessions, sending edit prompts, and verifying re-edited outputs. _Needs: OpenStoryline install, local servers on 127.0.0.1, model API keys in config.toml_  
  Path: `skills/firered-openstoryline/openstoryline-use`
- **papercut-explainer** [niche] (0xS4N4TG/papercut-explainer, MIT): Orchestrator for making a 9:16 cut-paper explainer reel from a link, idea to mp4, routing to the stage skills below. _Needs: Node 20+, Remotion, ffmpeg, Python, Chrome; the papercut library repo_  
  Path: `skills/papercut-explainer/papercut-explainer`
- **papercut-qa** [niche] (0xS4N4TG/papercut-explainer, MIT): Renders contact sheets from a papercut reel at set timestamps and checks them against the style checklist before delivery. _Needs: Remotion, Python numpy/Pillow_  
  Path: `skills/papercut-explainer/papercut-qa`
- **papercut-setup** [niche] (0xS4N4TG/papercut-explainer, MIT): Runs the papercut install.sh doctor/installer in minimal, standard or full mode (Node, ffmpeg, Remotion skills, TTS venv). _Needs: bash, brew/apt, npx (installs packages and models from the internet)_  
  Path: `skills/papercut-explainer/papercut-setup`
- **setup** [niche] (js-commit/video-editing-skills, MIT): First-run onboarding for that toolkit. _Needs: the js-commit repo_  
  Path: `skills/js-commit-video-editing/setup`
- **video-edit** [niche] (yerinsabraham/video-edit-skill, Apache-2.0): Orchestration wrapper around a script suite (edit.py, takes.py, captions.py…) for turning raw talking-head clips into a reel with three looks; only SKILL.md was provided so the referenced editing-rules and scripts are missing here. _Needs: python scripts not present in download, HyperFrames, ffmpeg, optional Apify token_  
  Path: `skills/yerinsabraham-video-edit/video-edit`
- **video-generate** [niche] (mg-studio-india/video-editing-skill, MIT): Opt-in paid AI b-roll (Gemini/Veo) with price gate and AI labelling. _Needs: GEMINI_API_KEY/OPENROUTER_API_KEY, sibling engine_  
  Path: `skills/mg-studio-pipeline/video-generate`
- **video-style** [niche] (mg-studio-india/video-editing-skill, MIT): Four preset styles, grade and aspect/reframe/audio presets. _Needs: engine_  
  Path: `skills/mg-studio-pipeline/video-style`
- **vidmoat-editing** [niche] (vidmoat/skills, Apache-2.0): A manual for driving the Vidmoat MCP, with a good inspect, edit, read receipts, preview loop and taste notes. _Needs: Vidmoat MCP_  
  Path: `skills/vidmoat/vidmoat-editing`
- **brand-setup** [unrated] (hassancs91/claude-youtube-editor, MIT): Makes this repo's videos look like YOUR channel instead of the house default — interviews you for palette, fonts, wordmark, motion energy, delivery specs and SFX taste, then rewrites brand.md + remotion/src/brand.ts + remotion/src/fonts.ts together and renders a proof card so you SEE it. Use whenever the user wants to set up or change their brand, rebrand the repo, "make it my colors/fonts", change the accent color,   
  Path: `skills/hassancs91-youtube-editor/brand-setup`
- **chengfeng-videocut-workbench** [unrated] (Agentchengfeng/chengfeng-videocut-skills, Apache-2.0): Operates an existing chengfeng-videocut project from the command line: look up words and positions, add or replace visual overlays, delete named words or clips, trim/split/move clips, change canvas ratio and read back to verify.  
  Path: `skills/agentchengfeng-videocut/chengfeng-videocut-workbench`
- **customize** [unrated] (js-commit/video-editing-skills, MIT): Make this toolkit work the user's way - remember a standing preference ("from now on...", "always...", "never..."), change how a skill works (edit its SKILL.md or scripts), create a new skill from a description, change an EditReview or BulkCut keyboard shortcut, or undo any of these. Use for "from now on", "remember that I like...", "stop doing X", "change how <skill> works", "make a skill that...", "add a step to...  
  Path: `skills/js-commit-video-editing/customize`
- **editing** [unrated] (Melvynx/video-agent-skills, MIT): Entry point for every video job - routes to studio-setup, insta-audit, studio-script, outliers, short-editing, youtube-editing, broll, steal, clips, short-translate, codex-images, vox, publish or pourquoi-acheter-editing-ia-pro, and continues the project already in progress. Use when the user says /editing, edit, montage, take, short, reel, video, script, audit, publish, or is not sure which video skill to use.  
  Path: `skills/melvynx-video-agent/editing`
- **new-project** [unrated] (js-commit/video-editing-skills, MIT): Create a folder for a new video project from the user's project layout (footage, audio, graphics, drafts, finals, work) under their projects folder, optionally noting the DaVinci Resolve project that goes with it, and explain briefly why the structure matters. Use when asked to "start a new project", "create a project for <video>", "new video called X", "set up folders for my next video", or right after setup.  
  Path: `skills/js-commit-video-editing/new-project`
- **ship-it** [unrated] (js-commit/video-editing-skills, MIT): One command from an approved draft to a video ready for YouTube, in the order the user configured - final master, loudness, title/description/chapters, thumbnails, and a paste sheet; the user then uploads in YouTube Studio and publishes or schedules. Holds only the order and the hand-offs; each step is done by its own skill (youtube-release, youtube-thumbnails, home-video, shorts). Use when the user says "ship it", "  
  Path: `skills/js-commit-video-editing/ship-it`
- **studio-setup** [unrated] (Melvynx/video-agent-skills, MIT): Sets up the creator's video editing studio, for shorts and YouTube videos, on their computer and in their project - tools, the video-agent/ folder, the render engine, the creator's voice.md, their default editing style (an onboarding on their colors, paper, fonts, captions, sound, Instagram CTA, real tool logos, logo and end card, with a preview on their own footage), permissions, and the optional accounts (Treg for   
  Path: `skills/melvynx-video-agent/studio-setup`
- **style-sampling** [unrated] (heygen-com/hyperframes, Apache-2.0): Make a new episode in a proven video style - Collage Explainer, Finance Explainer, Animated Science Explainer, 3D Brand Explainer, 3D True Crime - on the person's topic. Use for "an episode of", "in the style of", "sample this style", 「用这个风格做一集」. One video to copy is reverse-any-video.  
  Path: `skills/heygen-hyperframes/style-sampling`

## Long-form (YouTube, podcast, talks, tutorials) (44)

- **doc-storyteller** [core] (vidmoat/skills, Apache-2.0): Radio-cut method, no-speech pockets, ethics, cutaway timing _Needs: vidmoat API_  
  Path: `skills/vidmoat/doc-storyteller`
- **interview-doc** [core] (Viprasol-Tech/claude-video-editing-skills, MIT): Paper edit/radio edit, cover-every-cut rule, ethics guard against Frankenbites _Needs: video-studio-core_  
  Path: `skills/viprasol-video-studio/interview-doc`
- **interview-editor** [core] (vidmoat/skills, Apache-2.0): Natural-sounding tightening: keep breaths, vary pauses, rotate splice-hiding techniques _Needs: vidmoat tool API_  
  Path: `skills/vidmoat/interview-editor`
- **longform-retention** [core] (Viprasol-Tech/claude-video-editing-skills, MIT): MrBeast-memo-style retention structure with a clear time table (cold open, 3:00/6:00/~3 min re-engagement, ASL 3-6 s, SFX rate) _Needs: viprasol `video-studio-core` engine (plan.json, run.py, etc., not in this folder), ffmpeg, whisper_  
  Path: `skills/viprasol-video-studio/longform-retention`
- **podcast-editor** [core] (vidmoat/skills, Apache-2.0): Precise multicam holds, J/L frame offsets, loudness and clip rules _Needs: vidmoat tool API (switchAngle, reframeAuto)_  
  Path: `skills/vidmoat/podcast-editor`
- **podcast-episode** [core] (Viprasol-Tech/claude-video-editing-skills, MIT): Multicam switching rules, light filler removal, -16/-14 LUFS delivery, cold-open teaser, chapters _Needs: video-studio-core (multicam.py), ffmpeg_  
  Path: `skills/viprasol-video-studio/podcast-episode`
- **retention-editor** [core] (vidmoat/skills, Apache-2.0): Two-clock retention plan (visual changes vs pattern interrupts) and retention-graph diagnosis _Needs: same vidmoat tool API_  
  Path: `skills/vidmoat/retention-editor`
- **talking-head-ffmpeg** [core] (js-commit/video-editing-skills, MIT): App-free talking-head edit as a JSON recipe: b-roll bricks from contact sheets, lint, measured QC, loudnorm _Needs: Python 3, ffmpeg/ffprobe (nothing else); Resolve optional_  
  Path: `skills/js-commit-video-editing/talking-head-ffmpeg`
- **tutorial-screen** [core] (Viprasol-Tech/claude-video-editing-skills, MIT): Step-structured screen tutorial: zoom ranges, wait cutting, step chips, blur secrets _Needs: video-studio-core_  
  Path: `skills/viprasol-video-studio/tutorial-screen`
- **video-essay** [core] (Viprasol-Tech/claude-video-editing-skills, MIT): Script-first essay edit: beat percentages, 4-8 s shots, quote holds, attribution, fair-use cautions _Needs: video-studio-core, whisper, archive footage_  
  Path: `skills/viprasol-video-studio/video-essay`
- **video-essayist** [core] (vidmoat/skills, Apache-2.0): Narration wpm, runtime formula, quote hold math, fair-use caveat _Needs: vidmoat API_  
  Path: `skills/vidmoat/video-essayist`
- **youtube-editor** [core] (vidmoat/skills, Apache-2.0): Compact brief with derive-first list and acceptance criteria (promise by 0:30, chapters, -14 LUFS), plus sourced evidence notes _Needs: vidmoat editor tool API (cutRanges, punchIn, setChapters, agentWorkspace); advice portable, commands not_  
  Path: `skills/vidmoat/youtube-editor`
- **conference-talk** [useful] (Viprasol-Tech/claude-video-editing-skills, MIT): Slide/speaker switching, applause trimming, Q&A handling, accessible captions _Needs: video-studio-core, slides export_  
  Path: `skills/viprasol-video-studio/conference-talk`
- **course-editor** [useful] (vidmoat/skills, Apache-2.0): Evidence-based lesson length, caption and loudness specs, platform minimums _Needs: vidmoat API_  
  Path: `skills/vidmoat/course-editor`
- **course-module** [useful] (Viprasol-Tech/claude-video-editing-skills, MIT): One-objective lessons with accessibility and consistency rules _Needs: video-studio-core_  
  Path: `skills/viprasol-video-studio/course-module`
- **edit-longform** [useful] (coleygrantham/claude-video-editing-skills, MIT): A very large, Coley-specific long-form pipeline: word-level transcript cuts, lint/QA gates, graphics on exact words, frame-checked render; its pacing/QA numbers and motion-style note are the valuable part, the CapCut/Windows/RunPod/Codex plumbing is not portable _Needs: Python, ffmpeg, faster-whisper (GPU), Playwright/Node, MediaPipe, optionally CapCut + pycapcut/ccut, ElevenLabs (music/SFX via browser), RunPod + Codex for cloud mode; heavily personal paths (`%USERPR_  
  Path: `skills/coleygrantham-youtube-editing/edit-longform`
- **editing-glossary** [useful] (vidmoat/skills, Apache-2.0): Maps editing slang to technique, handy as a vocabulary index (command names are Vidmoat-only). _Needs: none for the vocabulary_  
  Path: `skills/vidmoat/editing-glossary`
- **explainer-video** [useful] (iart-ai/motion-skills, MIT): Script-first 30-90 s animated explainer pipeline with scene length from word count, caption limits and a one-core-idea structure, plus advice to avoid templated look. _Needs: rendering stack (HTML/canvas or Remotion), TTS optional_  
  Path: `skills/iart-motion-skills/explainer-video`
- **first-cut-davinci-dialogue** [useful] (Forward-Future/alexs-davinci-editing-skills, MIT): A tight first dialogue pass from a word-timed transcript. _Needs: DaVinci Resolve, transcript_  
  Path: `skills/forward-future-davinci/first-cut-davinci-dialogue`
- **long-form-youtube** [useful] (yaxeen/storytelling-skills, MIT): Script/structure skill: hook, open-loop chain, sag-point re-hook, chapter naming, one CTA _Needs: none_  
  Path: `skills/yaxeen-storytelling/long-form-youtube`
- **product-review** [useful] (Viprasol-Tech/claude-video-editing-skills, MIT): Verdict-first review structure, disclosure, spec cards, b-roll coverage _Needs: video-studio-core_  
  Path: `skills/viprasol-video-studio/product-review`
- **retention-audit** [useful] (yaxeen/storytelling-skills, MIT): Diagnoses retention graph by zone against a winner baseline _Needs: user's retention graph screenshot_  
  Path: `skills/yaxeen-storytelling/retention-audit`
- **screen-tutorial** [useful] (vidmoat/skills, Apache-2.0): Short but sound principles: preserve steps, zoom to verified control, end on result _Needs: vidmoat API_  
  Path: `skills/vidmoat/screen-tutorial`
- **talking-head** [useful] (vidmoat/skills, Apache-2.0): Word-driven workflow (cut, frame, captions, inserts, sound, check); heavy on vidmoat-specific commands, short-form leaning inserts _Needs: vidmoat API, stock SFX fetch_  
  Path: `skills/vidmoat/talking-head`
- **video-editing** [useful] (roysahar11/agentic-video-editing-collab, MIT): An umbrella workflow (inspect, plan, preview with ffmpeg, hand off via XML) with platform specs and anti-patterns. _Needs: ffmpeg, optional transcription, Premiere_  
  Path: `skills/roysahar-editing-collab/video-editing`
- **vlog** [useful] (Viprasol-Tech/claude-video-editing-skills, MIT): Vlog story structure, per-segment music, J-cuts, re-engagement every ~3 min _Needs: video-studio-core_  
  Path: `skills/viprasol-video-studio/vlog`
- **vlog-editor** [useful] (vidmoat/skills, Apache-2.0): Vlog structure and beat-sync/slow-mo cautions _Needs: vidmoat API, beat grid_  
  Path: `skills/vidmoat/vlog-editor`
- **edit-davinci-interview** [niche] (Forward-Future/alexs-davinci-editing-skills, MIT): Interview and multicam split-screen rules. _Needs: DaVinci Resolve_  
  Path: `skills/forward-future-davinci/edit-davinci-interview`
- **edit-davinci-video** [niche] (Forward-Future/alexs-davinci-editing-skills, MIT): A visual-pass checklist. _Needs: DaVinci Resolve_  
  Path: `skills/forward-future-davinci/edit-davinci-video`
- **edit-screen-recording** [niche] (Forward-Future/alexs-davinci-editing-skills, MIT): Native Inspector framing for screen recordings. _Needs: DaVinci Resolve_  
  Path: `skills/forward-future-davinci/edit-screen-recording`
- **speech_rough_cut_skill** [niche] (FireRedTeam/FireRed-OpenStoryline, Apache-2.0): Talking-video rough cut: ASR with timestamps, automatic speech_rough_cut node to drop filler, then check that the remaining sentences read complete. _Needs: OpenStoryline stack, ASR service (likely cloud)_  
  Path: `skills/firered-openstoryline/speech_rough_cut_skill`
- **brand-film** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): Brand film editor for Claude: turns founder and team interviews, product and place B-roll and a licensed track into a 2-3 min mission-driven hero film plus 60 s and 30 s cutdowns and social verticals, with brand-guide lower thirds and colour-matched cameras. Use when the user says 'make our brand film', 'company story video', 'about us video', 'manifesto film', 'founder story', 'corporate film for the website', 'cut   
  Path: `skills/viprasol-video-studio/brand-film`
- **explainer-producer** [unrated] (vidmoat/skills, Apache-2.0): Explainer Producer specialist, consulted for a narration-led teaching structure: pace sets length, one idea per segment, multimedia learning principles. Use when the user tags @explainer-producer or wants an explainer, article-to-video or training lesson planned; editing a screen recording is screen-tutorial.  
  Path: `skills/vidmoat/explainer-producer`
- **faceless-explainer** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): Faceless-channel editor: turns a script (or a recorded voice-over) into a finished explainer with no presenter on camera - offline TTS voice-over (Kokoro / Windows SAPI / say), one visual per sentence (B-roll, photos, charts, maps, kinetic type), heavy word-synced captions and a consistent channel template, in 16:9 and 9:16. Use when the user says: faceless video, make a video from this script, explainer with voice-o  
  Path: `skills/viprasol-video-studio/faceless-explainer`
- **narrative-film** [unrated] (vidmoat/skills, Apache-2.0): Story-led fiction: scene order kept, meaningful joins, per-shot correction before one look. Use for short films, scenes and make-it-feel-like-a-movie edits (Director type narrative_film); a look on its own is colour-grade, a documentary is doc-storyteller.  
  Path: `skills/vidmoat/narrative-film`
- **news-explainer** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): News and explainer editor for Claude: turns a presenter clip, voice-over or interview into a sourced, inverted-pyramid explainer (key fact first, why it matters, context, data, what next) with attribution on screen, charts and maps, neutral music, accurate captions, a 16:9 master and vertical cutdowns. Use when the user says 'make a news explainer', 'explain this story', 'news update video', 'breakdown of what happen  
  Path: `skills/viprasol-video-studio/news-explainer`
- **scene-editor** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): Narrative scene editor for scripted coverage (wide, mediums, overs, close-ups, inserts): builds line strings of every take, picks the best performance per line (emotion over continuity, Murch's Rule of Six), assembles the scene with J/L cuts and real reactions, times cuts to the end of thoughts and before blinks, checks the 180-degree and 30-degree rules, and hands over an EDL/FCPXML/OTIO turnover. Use when the user   
  Path: `skills/viprasol-video-studio/scene-editor`
- **short-film-finisher** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): Finishing editor for a locked short film or narrative piece: per-shot colour correction and shot matching, a creative look on the footage only, film texture, dialogue / music / effects mix to the delivery loudness, room tone, titles and credits, then masters - ProRes 422 HQ, H.264 web, audio stems, M&E, textless, subtitles - and QC. Use when the user says: finish my short film, colour and mix my film, festival master  
  Path: `skills/viprasol-video-studio/short-film-finisher`
- **slideshow-voiceover** [unrated] (vidmoat/skills, Apache-2.0): Narrated slideshows: a timing map where each image holds its line, voice inside the windows, push-ins, a ducked bed. Use for photo stories and faceless voiceover videos (Director type slideshow_voiceover).  
  Path: `skills/vidmoat/slideshow-voiceover`
- **testimonial-film** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): Customer testimonial editor for Claude: turns a real customer interview into a 60-150 s case-study film (result hook, problem, solution, numbers, recommendation) plus a 30 s cut and vertical clips, with the best soundbite first and every jump cut covered. Use when the user says 'edit this customer testimonial', 'make a case study video', 'client review video', 'success story', 'social proof video', 'cut the interview  
  Path: `skills/viprasol-video-studio/testimonial-film`
- **vlog-auto-edit** [unrated] (znyupup/ai-video-editing-skill, MIT): Automatic travel-vlog editing workflow: raw footage to finished video using ffmpeg plus a Python venv (Whisper, vision), Chinese-language source.  
  Path: `skills/znyupup-vlog-editing/vlog-auto-edit`
- **vox-pop** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): Vox-pop and street-interview editor: puts the question on screen, then many short answers grouped by intent (yes / no / surprising / funny), each trimmed to its strongest sentence, joined with quick J-cuts, name and location supers, and a closing answer that lands - in 16:9 and 9:16. Use when the user says: vox pop, street interviews, man-on-the-street video, asking strangers, public opinion video, what do people thi  
  Path: `skills/viprasol-video-studio/vox-pop`
- **walkthrough-tour** [unrated] (vidmoat/skills, Apache-2.0): Tours of a space or trip that keep the viewer oriented: an ordered journey, smooth moves, readable holds, small labels. Use for real estate, Airbnb, hotel and venue walkthroughs, travel videos and city tours.  
  Path: `skills/vidmoat/walkthrough-tour`
- **youtube-editing** [unrated] (Melvynx/video-agent-skills, MIT): Edits a full YouTube video from its two rushes (the screen recording and the camera recording, as separate files) into a simple, clean, efficient 1080p edit on a white background. Silences cut from the sound itself, filler words, retakes, mistakes and dead moments removed, then three views picked by what is said - the screen big with the face in a small rounded square, split screen, the face big - rounded cards with   
  Path: `skills/melvynx-video-agent/youtube-editing`

## Short-form, clips & ads (35)

- **clip-forge** [core] (lowdevco/Clip-Forge, MIT): Mode-based clipper (podcast, gameplay, sports, tutorial, general, edit-only) with 100-point scoring, real editing treatments (beats, punch, slowmo, captions) and a strict frame QC loop. _Needs: ffmpeg (libass), faster-whisper or sherpa-onnx, yt-dlp for links, Python, face tracking libs; also a Windows .bat helper to download on user's PC_  
  Path: `skills/lowdevco-clip-forge/clip-forge`
- **clip-miner-pro** [core] (Viprasol-Tech/claude-video-editing-skills, MIT): Strong rules for what makes a stand-alone clip, timing table, CTA back to full episode, two-speaker stack and QC checks. _Needs: video-studio-core, ffmpeg, whisper_  
  Path: `skills/viprasol-video-studio/clip-miner-pro`
- **clip-stream** [core] (alisadiq-ai/favstash-ai-video-editing-skills, Apache-2.0): Finds highlight moments in a long stream/VOD from loudness, speech, chat and scene cuts, then cuts them to 1080x1920 clips (center, fill or facecam-split layouts), also live. _Needs: ffmpeg, Node, local transcriber (hyperframes transcribe); yt-dlp/streamlink for downloads; no upload_  
  Path: `skills/favstash-film-looks/clip-stream`
- **edit-video** [core] (alisadiq-ai/favstash-ai-video-editing-skills, Apache-2.0): Base guide for short-form edits: retake detection, phone safe-area mask, caption/type floors, event-matched SFX, encoded-export review, and style-skill selection. _Needs: ffmpeg, optional HyperFrames, local helper scripts; Whisper-type transcription_  
  Path: `skills/favstash-film-looks/edit-video`
- **retention-reel** [core] (Viprasol-Tech/claude-video-editing-skills, MIT): Clear percent-based structure and rules for talking-head reels (hook by 1.5 s, ASL 1.5-3 s, caption cps, zoom rules) plus review/QC steps. _Needs: video-studio-core engine (in same pack), Python, ffmpeg, whisper_  
  Path: `skills/viprasol-video-studio/retention-reel`
- **short-form-edit** [core] (nateherkai/herk-edit-kit, MIT): Process-heavy creative-direction skill: open loops, three rough openings, separate first-3-s edit, event-mapped SFX, and a long verification gate list. _Needs: HyperFrames, GSAP, ffmpeg, Whisper or ElevenLabs Scribe; optional Kie.ai (paid generation); many companion skills and reference files not all present_  
  Path: `skills/nateherk-edit-kit/short-form-edit`
- **short-form-video** [core] (iart-ai/tiktok-video-skills, MIT): Compact, well-argued retention contract: hook grammar, arc timing, cut-rhythm numbers, loops, 900x1400 safe box and a frame-driven Remotion template. _Needs: Remotion (React/Node), ffmpeg_  
  Path: `skills/iart-tiktok/short-form-video`
- **shortform-strategist** [core] (vidmoat/skills, Apache-2.0): Short brief with pixel safe zones, cadence, loop design and ACCEPT checks. _Needs: Vidmoat Director editing tool API (reframeAuto, addCaptions etc.); numbers are portable_  
  Path: `skills/vidmoat/shortform-strategist`
- **shorts** [core] (AgriciDaniel/claude-shorts, MIT): Interactive 10-step long→short pipeline with a clear scoring rubric (5 weighted dimensions), boundary snapping, 3 caption styles with exact specs, per-platform encode and safe-zone tables. _Needs: ffmpeg, faster-whisper (GPU helpful), Remotion + Node/npm, Python venv; installs PyTorch via setup.sh (pip index download.pytorch.org)_  
  Path: `skills/agricidaniel-claude-shorts/shorts`
- **shorts** [core] (js-commit/video-editing-skills, MIT): Finished long-form → Shorts with scout/framing agents, face budget, safe zones, QC sheet and metadata guidance. _Needs: ffmpeg, transcribe tool, custom agents (shorts-scout, shorts-framing-director) and a tools/ folder not in the download; optional DaVinci Resolve Studio_  
  Path: `skills/js-commit-video-editing/shorts`
- **ugc-ad-matrix** [core] (Viprasol-Tech/claude-video-editing-skills, MIT): Hook × body × CTA test matrix, native UGC look, ratios and raw Spark versions, ethics and QC. _Needs: video-studio-core, ffmpeg_  
  Path: `skills/viprasol-video-studio/ugc-ad-matrix`
- **ugc-creator** [core] (vidmoat/skills, Apache-2.0): Best compliance-aware UGC ad brief: product by 3 s, 21-34 s, safe-zone union, disclosure, claims, hook variants. _Needs: Vidmoat Director API (principles portable)_  
  Path: `skills/vidmoat/ugc-creator`
- **ad-director** [useful] (vidmoat/skills, Apache-2.0): Premise/purpose-per-shot creative direction for ads; light on numbers. _Needs: Vidmoat Director API_  
  Path: `skills/vidmoat/ad-director`
- **ad-ladder** [useful] (Viprasol-Tech/claude-video-editing-skills, MIT): Rebuilds one commercial into 60/30/15/6 s versions with frame-exact length and legal supers; more TV/commercial than short-form. _Needs: video-studio-core, licensed music_  
  Path: `skills/viprasol-video-studio/ad-ladder`
- **ad-promo** [useful] (vidmoat/skills, Apache-2.0): Generic ad/promo recipe with supplied-facts rule and CTA over picture. _Needs: Vidmoat Director API_  
  Path: `skills/vidmoat/ad-promo`
- **edit-shorts** [useful] (coleygrantham/claude-video-editing-skills, MIT): Detailed, opinionated product-demo Shorts style (split screen/facecam, 4-second test, caption dwell rules, accuracy audits) but heavily tied to one creator's workflow and file layout. _Needs: CapCut or headless ffmpeg/Node render, python templates, Whisper, ElevenLabs Music via browser, optional RunPod cloud, OneDrive paths, YouTube analytics script; only SKILL.md read in depth_  
  Path: `skills/coleygrantham-youtube-editing/edit-shorts`
- **kinetic-reel-editor** [useful] (aminulzisan/kinetic-reel-editor, MIT): Turns a talking video into one of six fixed kinetic-type reel styles with a director's guide for scenes, hero words and sound; scripts produce a first cut you then refine. _Needs: ffmpeg, Python, whisper model download, Node/headless renderer, bundled fonts/sounds (~5 min render per minute of video)_  
  Path: `skills/aminulzisan-kinetic-reel/kinetic-reel-editor`
- **long-to-shorts** [useful] (vidmoat/skills, Apache-2.0): Concise 6-step find/trim/reframe/caption/hook/audio recipe. _Needs: Vidmoat Director API_  
  Path: `skills/vidmoat/long-to-shorts`
- **make-short** [useful] (hassancs91/claude-faceless-shorts-creator, MIT): Builds a fully code-drawn 1080x1920 ~40 s short from a topic: hook-first beat grammar, ~2.7 words/s VO windows, loop ending, word-synced ElevenLabs captions and SFX pass. _Needs: Remotion/Node, Python, ffmpeg, ElevenLabs key (paid service), the author's repo layout_  
  Path: `skills/hassancs91-faceless-shorts/make-short`
- **platform-pack** [useful] (Viprasol-Tech/claude-video-editing-skills, MIT): Per-platform export presets, loudness and safe-zone percentage table, multi-platform delivery + QC. _Needs: video-studio-core_  
  Path: `skills/viprasol-video-studio/platform-pack`
- **product-motion-ads** [useful] (alisadiq-ai/favstash-ai-video-editing-skills, Apache-2.0): Builds a vertical motion-graphics ad from a product's own app, screenshots or photos with optional voiceover and frame-accurate SFX, no camera footage. _Needs: HyperFrames/ffmpeg, product assets; optional TTS (ElevenLabs = paid service)_  
  Path: `skills/favstash-film-looks/product-motion-ads`
- **remotion-ads** [useful] (Maartenlouis/remotion-ads, MIT): Remotion recipe for Reels ads (9:16, 4 scenes Hook-Problem-Solution-CTA), 16:9 explainers and carousels with ElevenLabs word-level captions, safe zones and copy frameworks. _Needs: Remotion, ElevenLabs key (paid service); Meta campaign management is optional_  
  Path: `skills/maartenlouis-remotion-ads/remotion-ads`
- **saas-launch-demo** [useful] (Viprasol-Tech/claude-video-editing-skills, MIT): Product demo structure (outcome first, three features, cut waits, hide PII). _Needs: video-studio-core, screen recording_  
  Path: `skills/viprasol-video-studio/saas-launch-demo`
- **make-ai-short** [niche] (hassancs91/claude-faceless-shorts-creator, MIT): Generative short with a locked recurring character animated by a video model, voiced and captioned, with cost stated first and a seamless first-frame/last-frame loop. _Needs: fal (FAL_KEY) and ElevenLabs keys (paid services), Remotion, author's repo_  
  Path: `skills/hassancs91-faceless-shorts/make-ai-short`
- **make-vox** [niche] (hassancs91/claude-faceless-shorts-creator, MIT): Builds Vox-style paper-collage documentary shorts by splitting scenes into image layers (cutouts, maps, chips) and animating them with a virtual camera. _Needs: Remotion, Python pillow/rembg/playwright, image-generation API, author's repo_  
  Path: `skills/hassancs91-faceless-shorts/make-vox`
- **micro-drama** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Vertical drama episode structure and cliffhanger rules. _Needs: video-studio-core_  
  Path: `skills/viprasol-video-studio/micro-drama`
- **short-form-video** [niche] (nateherkai/herk-edit-kit, MIT): Legacy scaffold for one author's "May Shorts" compositions (face-mode choreography, karaoke captions); the skill itself says use short-form-edit for new work. _Needs: HyperFrames, GSAP, ffmpeg, ElevenLabs Scribe or alt_  
  Path: `skills/nateherk-edit-kit/short-form-video`
- **stick-figure** [niche] (artemnovitckii/claude-animation-skills, MIT): Builds a 30-45 s 9:16 stick-figure explainer reel in code from a topic, with voiceover, 1-2 word captions, whip transitions and cartoon SFX. _Needs: Node, ffmpeg, Python venv + ~1 GB local voice models (Kokoro); optional ElevenLabs API key (paid service)_  
  Path: `skills/artemnovitckii-animation/stick-figure`
- **trailer-teaser** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Three-act trailer/teaser cutting to music with card timing rules. _Needs: video-studio-core, licensed music_  
  Path: `skills/viprasol-video-studio/trailer-teaser`
- **clips** [unrated] (Melvynx/video-agent-skills, MIT): Turns one long video (YouTube link, podcast, webinar, livestream, or a local file) into finished vertical shorts. Use when the user says long to short, repurpose, long video to shorts, clips from my video, podcast clips, cut my YouTube video into shorts, or gives a long video link. Finds clips that stand alone (one idea, 20 to 60 seconds), scores them, cuts them and edits each one with short-editing (split-screen pap  
  Path: `skills/melvynx-video-agent/clips`
- **reaction-duet** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): Reaction / duet / stitch editor: combines a source clip with the creator's facecam reaction in a picture-in-picture, split-screen or stitch layout, keeps the two in sync, ducks the source audio under the reactor's voice, freezes or zooms on the moment being reacted to, and delivers a 9:16 short with captions and an on-screen credit. Use when the user says: reaction video, react to this clip, duet, stitch, split scree  
  Path: `skills/viprasol-video-studio/reaction-duet`
- **short-editing** [unrated] (Melvynx/video-agent-skills, MIT): Edits a talking-head take end to end into a paper-style motion design short (1080x1920, also 1:1 and 16:9) with its own render engine (Node + Chrome + ffmpeg, free, offline). Use when the user says edit, cut, captions, subtitles, motion design, montage, "make it a short", render, or gives a recording from video-agent/takes/. Transcribes locally with word timings (whisper.cpp, or ElevenLabs when a key is set), cuts ev  
  Path: `skills/melvynx-video-agent/short-editing`
- **short-translate** [unrated] (Melvynx/video-agent-skills, MIT): Translates a talking-head take (or a finished video) into another language with the creator's own cloned voice through ElevenLabs Dubbing, using their ElevenLabs API key - sets the key up, trims the take first so no stutter is paid for, estimates the minutes, sends it after a yes, waits, lays the dubbed voice back on the image, then hands the translated take to short-editing for captions in the new language. Use when  
  Path: `skills/melvynx-video-agent/short-translate`
- **studio-script** [unrated] (Melvynx/video-agent-skills, MIT): The scriptwriter of the creator's videos - short-form scripts (YouTube Shorts, TikTok, Instagram Reels, 30 to 60 s) in their own voice from video-agent/voice.md, each on a concept proven by the niche's outliers, with 3 scored hooks from 22 formulas, a re-hook, triggers, offer proximity, quality gates, timing at their pace and visual notes, then a humanize pass (invisible characters, AI words in English and French, AI  
  Path: `skills/melvynx-video-agent/studio-script`
- **trailer-editor** [unrated] (vidmoat/skills, Apache-2.0): Trailer Editor specialist, consulted for a trailer structure: three acts, cut lengths that halve into a hard stop, silence before the title, a button after it. Use when the user tags @trailer-editor or asks for a trailer or teaser cut from footage.  
  Path: `skills/vidmoat/trailer-editor`

## Talking-head reel formats (20)

- **heditor** [core] (pycodebr/heditor, MIT): Turns talking-head, class, live or podcast footage into 1080x1920 reels or 16:9/1:1/4:5 long-form with pause removal, chapters, captions, lower thirds, SFX, music mix and many named styles, plus safe-zone and QA rules. _Needs: heditor CLI, ffmpeg, Node/Remotion, transcription; some styles use generation APIs; free Mixkit stock search_  
  Path: `skills/pycodebr-heditor/heditor`
- **talking-head-b-roll** [core] (iart-ai/motion-skills, MIT): Transcribes a talking-head recording, decides line by line when to show the speaker, overlay a graphic or cover with a full-frame graphic, and renders a layer over the untouched original with automated checks (face box, cover length, edge margins). _Needs: Node, ffmpeg, local transcription (whisper-style), headless browser_  
  Path: `skills/iart-motion-skills/talking-head-b-roll`
- **adaptive-glass** [useful] (alisadiq-ai/favstash-ai-video-editing-skills, Apache-2.0): Style for talking-head product/tool reels: speaker plus moving proof in footage-matched glass panels, with half/third/full-proof layouts at 1080x1920, centered captions and event-matched sound. _Needs: ffmpeg/HyperFrames, edit-video base_  
  Path: `skills/favstash-film-looks/adaptive-glass`
- **breakout-card** [useful] (alisadiq-ai/favstash-ai-video-editing-skills, Apache-2.0): Style with the speaker in a bottom rounded card, head breaking out above it, dark pills and 1-2 word captions, alternating with full-camera beats. _Needs: Python, ffmpeg, bundled Montserrat font_  
  Path: `skills/favstash-film-looks/breakout-card`
- **chatgpt-short-video-editor** [useful] (Jaycheng1103/chatgpt-video-editing-skills, MIT): Guided flow that transcribes a video with ElevenLabs Scribe, lets the user pick transcript parts to delete, studies a reference short, then cuts a vertical 1080x1920 subtitled short with 720p preview and verification. _Needs: video-use, ffmpeg, HyperFrames, ElevenLabs key (paid service, cloud upload with consent), Agent Reach_  
  Path: `skills/jaycheng-video-editing/chatgpt-short-video-editor`
- **motion-effects** [useful] (alisadiq-ai/favstash-ai-video-editing-skills, Apache-2.0): Library of 33 named motion effects for talking-head reels (kinetic hook, gravity drop, orbit, paper cut, rewind) with one design system and words placed behind the speaker. _Needs: Python/Node, HyperFrames (incl. remove-background), ffmpeg, edit-video base_  
  Path: `skills/favstash-film-looks/motion-effects`
- **paper-grid** [useful] (alisadiq-ai/favstash-ai-video-editing-skills, Apache-2.0): Style with a white grid pane above the speaker showing one animated UI artifact per spoken line, for tool/repo/feature explainers. _Needs: Python, Playwright + Chrome, ffmpeg, edit-video_  
  Path: `skills/favstash-film-looks/paper-grid`
- **text-over-footage** [useful] (alisadiq-ai/favstash-ai-video-editing-skills, Apache-2.0): Style for one readable line of text over matching B-roll (jokes, POV, setup/payoff) with specific type, position and hold-time defaults. _Needs: ffmpeg or HyperFrames, edit-video_  
  Path: `skills/favstash-film-looks/text-over-footage`
- **split-screen** [niche] (vidmoat/skills, Apache-2.0): Layout and audio hierarchy for split screen and PiP. _Needs: Vidmoat applyLayout_  
  Path: `skills/vidmoat/split-screen`
- **behind-the-person** [unrated] (artemnovitckii/claude-editing-skills, MIT): Edits a talking-head clip so the graphics sit BEHIND the speaker. The speaker is cut out and stays in front of a panel (a grid of posts, a bar chart or a screenshot), big words land on the chest as they are said, and a profile card counts a number up. Use when the user runs /behind-the-person or asks for "visuals behind me", "graphs behind the person" or a professional depth effect on a 9:16 clip.  
  Path: `skills/artemnovitckii-reel-editing/behind-the-person`
- **explainer** [unrated] (artemnovitckii/claude-editing-skills, MIT): Edits a talking-head clip into an explainer reel. The speaker sits low in a rounded panel on a light backdrop with their head breaking out over its top edge, and the top of the frame explains the point with visuals (a before-to-after comparison with an arrow, or a numbered list). White captions set the key words in a serif. Use when the user runs /explainer or asks for "me at the bottom, visuals on top" on a 9:16 cli  
  Path: `skills/artemnovitckii-reel-editing/explainer`
- **orbit-reel** [unrated] (artemnovitckii/claude-editing-skills, MIT): Portrait image cards travel around the speaker in a 3D ring, passing behind the head and across the foreground. Use for /orbit-reel or to apply this specific portrait-video treatment.  
  Path: `skills/artemnovitckii-reel-editing/orbit-reel`
- **picture-stack** [unrated] (artemnovitckii/claude-editing-skills, MIT): A small cluster of photographs floats above the speaker in the original room, then one photograph takes focus. Use for /picture-stack or to apply this specific portrait-video treatment.  
  Path: `skills/artemnovitckii-reel-editing/picture-stack`
- **ranking-list** [unrated] (artemnovitckii/claude-editing-skills, MIT): Edits a talking-head clip into a tier-list ranking reel. An S-to-F tier table sits on the speaker's chest, each item pops up as it is named and drops into its tier when the verdict lands, with an orange title on top and spoken captions just under the chin. Use when the user runs /ranking-list or asks for a tier list, a ranking reel or "rank these" on a 9:16 clip.  
  Path: `skills/artemnovitckii-reel-editing/ranking-list`
- **scene-switch** [unrated] (artemnovitckii/claude-editing-skills, MIT): Full-frame photographic backgrounds cut behind a continuously visible isolated speaker. Use for /scene-switch or to apply this specific portrait-video treatment.  
  Path: `skills/artemnovitckii-reel-editing/scene-switch`
- **shape-shift** [unrated] (artemnovitckii/claude-editing-skills, MIT): A photographic match cut aligns circular subjects at one fixed anchor while the speaker stays established below. Use for /shape-shift or to apply this specific portrait-video treatment.  
  Path: `skills/artemnovitckii-reel-editing/shape-shift`
- **split-screen** [unrated] (artemnovitckii/claude-editing-skills, MIT): Edits a talking-head clip into the classic half-and-half reel. Visuals and animation fill the top half (a step badge, a serif headline and a window showing the point), the speaker fills the bottom half, and bold uppercase captions sit on the seam between them. Use when the user runs /split-screen or asks for a split screen, "visuals on top, me on the bottom" or a tutorial-step reel on a 9:16 clip.  
  Path: `skills/artemnovitckii-reel-editing/split-screen`
- **storytelling** [unrated] (artemnovitckii/claude-editing-skills, MIT): Edits a talking-head clip into a storytelling reel. Three simple image cards run across the top, with a bold black-box title and a small white subtitle under them, all landing together over one continuous take with simple TikTok-style captions (white, black outline, 1 to 3 words). Use when the user runs /storytelling or asks for a story or proof reel, "three images and a title", or a lead-magnet style edit on a 9:16   
  Path: `skills/artemnovitckii-reel-editing/storytelling`
- **trial-reels** [unrated] (artemnovitckii/claude-editing-skills, MIT): Turns one talking-head clip into 3 visually distinct reels to post as Instagram trial reels, so you can see which look wins. Version 1 has a big yellow title and karaoke captions, version 2 a white post-card header with punch-in zooms and bold uppercase captions, and version 3 a dark grid backdrop with a pixel-font stat and the clip in an orange frame. Use when the user runs /trial-reels or asks for trial reel versio  
  Path: `skills/artemnovitckii-reel-editing/trial-reels`
- **visual-notes** [unrated] (artemnovitckii/claude-editing-skills, MIT): An image above the isolated speaker changes from a complete view to a deliberate close-up detail. Use for /visual-notes or to apply this specific portrait-video treatment.  
  Path: `skills/artemnovitckii-reel-editing/visual-notes`

## Cut craft, pacing & B-roll (25)

- **aroll-draft** [core] (js-commit/video-editing-skills, MIT): Hands-off first cut of a talking-head take: chunked LLM edit, waveform-snapped cuts, hidden-retake flags, Resolve/XML output; tuning table of silence flags _Needs: Python 3, ffmpeg, a transcription engine (local "voz" on Apple silicon or ElevenLabs API), DaVinci Resolve Studio for timeline build, Claude subagents_  
  Path: `skills/js-commit-video-editing/aroll-draft`
- **beat-sync-editing** [core] (iart-ai/motion-design-skills, MIT): Editing rhythm craft: BPM-to-frames maths, phrase-based cuts, cut-on-action, J/L cuts with frame offsets, speed-ramp templates and a pacing arc, expressible as NLE or Remotion frame numbers. _Needs: none (NLE or Remotion optional)_  
  Path: `skills/iart-motion-design/beat-sync-editing`
- **cut-mistakes** [core] (nateherkai/herk-edit-kit, MIT): Review-gated stutter/false-start/retake finder and approved-cut applier _Needs: Node, ffmpeg, transcript_  
  Path: `skills/nateherk-edit-kit/cut-mistakes`
- **cut-silences** [core] (nateherkai/herk-edit-kit, MIT): Deterministic silence trimmer with concrete defaults (0.55/0.14-0.24/0.22/0.34) emitting EDL + retimed transcript _Needs: Node, ffmpeg, word-level transcript (ElevenLabs Scribe by default = paid API key; Whisper alternatives)_  
  Path: `skills/nateherk-edit-kit/cut-silences`
- **dead-air-cleanup** [core] (vidmoat/skills, Apache-2.0): Silence/filler removal with padding numbers and review gate _Needs: vidmoat API (trimSilence/cutRanges)_  
  Path: `skills/vidmoat/dead-air-cleanup`
- **j-l-cuts** [core] (vidmoat/skills, Apache-2.0): How to build J/L cuts (0.3-1 s), handles, room-tone cover _Needs: vidmoat API (detachAudio)_  
  Path: `skills/vidmoat/j-l-cuts`
- **pacing** [core] (vidmoat/skills, Apache-2.0): Shot-length medians, cut rules and transitions meaning. _Needs: none (commands are Vidmoat-only)_  
  Path: `skills/vidmoat/pacing`
- **reframing** [core] (vidmoat/skills, Apache-2.0): No-letterbox face-following reframe and layouts. _Needs: Vidmoat Director API_  
  Path: `skills/vidmoat/reframing`
- **broll-brick-layer** [useful] (js-commit/video-editing-skills, MIT): Matches b-roll to words and places it on a Resolve track with flicker/seam audits (rules apply anywhere) _Needs: DaVinci Resolve Studio with scripting, Python; optional free stock downloads_  
  Path: `skills/js-commit-video-editing/broll-brick-layer`
- **broll-director** [useful] (erduo1998-cell/erduo-broll-loop-engineering, MIT): Turns a full SRT and design into millisecond shot truth (normal shot 5-12 s), semantic chapters, a visual world and revisable per-shot creative proposals. _Needs: pipeline JSON schemas/scripts from the erduo repo_  
  Path: `skills/erduo-broll-loop/broll-director`
- **camera-motion** [useful] (vidmoat/skills, Apache-2.0): Punch-ins, Ken Burns, shake, rack focus and easing, with numbers. _Needs: Vidmoat motion tools_  
  Path: `skills/vidmoat/camera-motion`
- **editorial-cut-craft** [useful] (Batu1-1an/editorial-cut-craft, MIT): 24 numbered editorial rules plus a pre-export review gate, with symptom triage. Many numbers are tagged heuristic and derived from a few ad analyses. _Needs: none (tool-adapters needs ffmpeg)_  
  Path: `skills/batu1-1an-editorial-cut-craft/editorial-cut-craft`
- **multicam-angles** [useful] (js-commit/video-editing-skills, MIT): Assigns camera A/B/PiP per segment from the transcript with min run 2 s and anti-flicker pass _Needs: DaVinci Resolve Studio scripting, two synced cameras_  
  Path: `skills/js-commit-video-editing/multicam-angles`
- **shot-composition** [useful] (iart-ai/motion-design-skills, MIT): Frame composition guide: 12-col grid, thirds focal point, parallax layer speeds, camera-move specs and per-aspect title-safe margins incl. 9:16 top ~13% / bottom ~19%. _Needs: none (guidance)_  
  Path: `skills/iart-motion-design/shot-composition`
- **speed-ramps** [useful] (vidmoat/skills, Apache-2.0): Speed-curve integral, ramp shapes and slow-mo numbers. _Needs: Vidmoat keyframe tool_  
  Path: `skills/vidmoat/speed-ramps`
- **video-reference** [useful] (zenstory-ai/video-recap-skills, MIT): Locally measures finished reference videos (first-3-second frame strip, layout, shot count, speech density, gap stats) and writes REFERENCE_NOTES.md and reference_metrics.json as soft baselines. _Needs: Python 3.10+, ffmpeg/ffprobe, all local_  
  Path: `skills/zenstory-video-recap/video-reference`
- **broll-library** [niche] (js-commit/video-editing-skills, MIT): Builds a searchable b-roll index from past projects and describes clips from contact sheets _Needs: Python, ffmpeg, Resolve .drp optionally_  
  Path: `skills/js-commit-video-editing/broll-library`
- **edit-review-notes** [niche] (js-commit/video-editing-skills, MIT): Turns timestamped review notes into edits (additive first, structural second); tied to the author's EditReview app _Needs: Resolve Studio or talking-head-ffmpeg recipe, EditReview app, Python_  
  Path: `skills/js-commit-video-editing/edit-review-notes`
- **footage-triage** [niche] (js-commit/video-editing-skills, MIT): Sorts imported footage into project/archive/b-roll/trash with an approval page; filing workflow rather than editing craft _Needs: Python, contact sheets, the repo's settings tooling_  
  Path: `skills/js-commit-video-editing/footage-triage`
- **broll** [unrated] (Melvynx/video-agent-skills, MIT): The creator's own B-roll (their clips, screen recordings, photos) turned into a library any agent can search in one grep - scanned once with ffprobe and ffmpeg (length, orientation, date, GPS, one contact sheet per clip), tagged by cheap Haiku sub-agents (title, description, mood, keywords, creator on screen), then placed full screen in a short by short-editing. Use for /broll setup, /broll add, /broll use, /broll se  
  Path: `skills/melvynx-video-agent/broll`
- **chengfeng-cut** [unrated] (Agentchengfeng/chengfeng-videocut-skills, Apache-2.0): Chinese talking-head cutter: word-level transcript, dictionary-corrected spelling, five scan passes for slips and repeats, then a reviewed list of words to delete (it does not cut media itself).  
  Path: `skills/agentchengfeng-videocut/chengfeng-cut`
- **clean-cut** [unrated] (hassancs91/claude-youtube-editor, MIT): Step 1 of the AI Video Editor pipeline — turn raw talking-head footage into a clean master cut. Use when the user wants to "clean cut", "cut the raw footage", "remove filler / dead air / bad takes", "tighten the pacing", produce cuts.json, run the cut editor, or render a cleaned preview/master for a video-N project in this repo. Covers audio extraction, AssemblyAI transcription, authoring cuts.json (keeps/cuts/fluff   
  Path: `skills/hassancs91-youtube-editor/clean-cut`
- **cut-the-curve** [unrated] (heygen-com/hyperframes, Apache-2.0): The technique catalog: five velocity-matched SEAMS (zoom-through, INVERSE zoom-through, cut-the-curve, waterfall cut, rack-focus blur-cut) plus the two in-scene techniques — waterfall ENTRY (staggered arrival cascades for title cards / segment openers) and the nudge curve (slow-fast-slow three-phase group slides). Covers partial-travel (~12% of frame) velocity matching via mirrored power4 eases, the Z scale-sign rule  
  Path: `skills/heygen-hyperframes/cut-the-curve`
- **cut-video** [unrated] (louisedesadeleer/cut-video, MIT): Tighten a long recording aggressively — remove silences, fillers, hedges, false starts, and repetitions while preserving laughs and comedic pauses. Cuts are driven by Montreal Forced Aligner (MFA) word boundaries (auto-installs on first run), not raw Whisper timestamps. Use when the user pastes a video and says "cut this", "tighten this video", "remove silences", "strip ums", "clean this up", or any variant of "make   
  Path: `skills/louisedesadeleer-cut-video/cut-video`
- **seam-craft** [unrated] (heygen-com/hyperframes, Apache-2.0): Render-correctness doctrine for scene-to-scene seams in HyperFrames launch videos — the prerequisites that make transitions composite correctly on the master timeline. Load when assembling the master timeline / index.html, when a white flash appears at a cut or crossfade seam (especially on dark films), when reasoning about why a transition opacity dip shows through, or when verifying the render-side mechanics of how  
  Path: `skills/heygen-hyperframes/seam-craft`

## Captions & subtitles (11)

- **accessibility-lead** [core] (vidmoat/skills, Apache-2.0): Caption, contrast and flash standards tied to WCAG, with an acceptance test and a cps script. _Needs: Node for the optional script_  
  Path: `skills/vidmoat/accessibility-lead`
- **accessibility-pack** [core] (Viprasol-Tech/claude-video-editing-skills, MIT): SDH, audio description and caption compliance. _Needs: video-studio-core, TTS_  
  Path: `skills/viprasol-video-studio/accessibility-pack`
- **caption-animation** [core] (iart-ai/tiktok-video-skills, MIT): Word-timed karaoke caption spec (page sizing, type size, stroke, safe placement, burn-in vs sidecar) with code. _Needs: Remotion, @remotion/captions, Whisper (whisper.cpp) or AssemblyAI_  
  Path: `skills/iart-tiktok/caption-animation`
- **caption-styling** [core] (vidmoat/skills, Apache-2.0): The best tool-agnostic caption spec: lines, cps, safe zones, ASS burn-in and a checker script. _Needs: ffmpeg with libass, Python 3.8+ for the checker_  
  Path: `skills/vidmoat/caption-styling`
- **captions** [useful] (vidmoat/skills, Apache-2.0): Placement, sizing and emphasis rules tied to Vidmoat's addCaptions API. _Needs: Vidmoat transcribe/addCaptions_  
  Path: `skills/vidmoat/captions`
- **video-captions** [useful] (mg-studio-india/video-editing-skill, MIT): A clean caption look with a keyword accent and a pop. _Needs: the mg/HyperFrames pipeline_  
  Path: `skills/mg-studio-pipeline/video-captions`
- **subtitle_imitation_skill** [niche] (FireRedTeam/FireRed-OpenStoryline, Apache-2.0): Rewrites narration for a video in the voice of a user-supplied reference text while staying faithful to what the clips actually show. _Needs: OpenStoryline stack (clip-understanding results)_  
  Path: `skills/firered-openstoryline/subtitle_imitation_skill`
- **video-transcribe** [niche] (mg-studio-india/video-editing-skill, MIT): A Hinglish Whisper transcript with word-snapped timing. _Needs: whisper-cli, Hinglish model_  
  Path: `skills/mg-studio-pipeline/video-transcribe`
- **captions-overlay** [unrated] (heygen-com/hyperframes, Apache-2.0): Overlay doctrine for captions in HyperFrames videos — the caption MODEL (drop / rail / embed) and the rule that captions are an OVERLAY composited on top of the film, never a reserved bottom band you shift content up to avoid. Load when adding captions/subtitles to a talking-head or launch video, when deciding whether a phrase should be dropped, ride the verbatim rail, or be promoted to a scarce embedded climax, when  
  Path: `skills/heygen-hyperframes/captions-overlay`
- **chengfeng-subtitle** [unrated] (Agentchengfeng/chengfeng-videocut-skills, Apache-2.0): Builds subtitles for an already-cut talking-head video from the word-level transcript and cut ledger (no re-transcribing), fixes mis-heard proper nouns via a dictionary, splits by sentence and reviews screen by screen.  
  Path: `skills/agentchengfeng-videocut/chengfeng-subtitle`
- **subtle** [unrated] (0xpratzyy/subtle, MIT): Transcribe and render animated captions or export SRT locally from video or audio. Use for word-by-word subtitles, highlighted keywords or prices, Hinglish captions, text behind a speaker, or beat-synced lyric videos. Includes 39 styles, editable word timings, and visual checks for the finished render. Supports OpenCode on Windows with faster-whisper.  
  Path: `skills/0xpratzyy-subtle/subtle`

## Audio, music & sound (16)

- **audio-cleanup** [core] (vidmoat/skills, Apache-2.0): Maps noise, hum, sibilance and level problems to the right control, and explains why peak-normalise and low-cut "denoise" mislead. _Needs: Vidmoat tools (numbers portable)_  
  Path: `skills/vidmoat/audio-cleanup`
- **audio-ducking** [core] (vidmoat/skills, Apache-2.0): The best-quantified ducking and loudness recipe, with ffmpeg commands, a measured sidechain and a Python envelope script. _Needs: ffmpeg 4.4+, Python 3.8+ for the script_  
  Path: `skills/vidmoat/audio-ducking`
- **sound-designer** [core] (vidmoat/skills, Apache-2.0): A brief with a layer hierarchy, voice-chain numbers, duck figures and acceptance tests. _Needs: Vidmoat tools (numbers portable)_  
  Path: `skills/vidmoat/sound-designer`
- **beat-sync** [useful] (vidmoat/skills, Apache-2.0): Measure the beat grid, cut on downbeats, transitions on the beat, and AMV extras. _Needs: Vidmoat audio_inspect/sliceClip, or any beat tracker_  
  Path: `skills/vidmoat/beat-sync`
- **montage-music** [useful] (js-commit/video-editing-skills, MIT): Choose cues, pick entry and hit points, set levels and rights. _Needs: ffmpeg, Python, optional librosa and yt-dlp_  
  Path: `skills/js-commit-video-editing/montage-music`
- **music-bed** [useful] (vidmoat/skills, Apache-2.0): Music and SFX under an edit, with duck-to math and licence cautions. _Needs: Vidmoat musicBed/autoDuck, stock or Lyria_  
  Path: `skills/vidmoat/music-bed`
- **smooth-davinci-audio-cuts** [useful] (Forward-Future/alexs-davinci-editing-skills, MIT): Two-frame centred audio crossfades at dialogue cuts. _Needs: DaVinci Resolve_  
  Path: `skills/forward-future-davinci/smooth-davinci-audio-cuts`
- **suggest-sfx** [useful] (hassancs91/claude-faceless-shorts-creator, MIT): Plans tasteful sound effects synced to beats and word times from a reusable library, with user audit before a ducked mix; cues loudness-normalised near -20 LUFS, story cues at least +4 dB over voice-only. _Needs: ffmpeg, Python, ElevenLabs SFX API (paid) for generating misses, author's repo_  
  Path: `skills/hassancs91-faceless-shorts/suggest-sfx`
- **video-audio** [useful] (mg-studio-india/video-editing-skill, MIT): A principled two-pass voice chain (WPE → DeepFilterNet), with a symptom table. _Needs: Python, DeepFilterNet binary, WPE, the mg pipeline_  
  Path: `skills/mg-studio-pipeline/video-audio`
- **elevenlabs** [niche] (digitalsamba/agent-video-toolkit, MIT): Reference for generating voiceover, sound effects, music and cloned voices through the ElevenLabs API, with model and voice-setting tables. _Needs: ElevenLabs API key (paid service), cloud upload of script text_  
  Path: `skills/digitalsamba-agent-video-toolkit/elevenlabs`
- **papercut-voice** [niche] (0xS4N4TG/papercut-explainer, MIT): Voices a papercut reel (local Qwen3-TTS, own recording or placeholder) and builds word timings/captions; delivery rules include 0.3-0.4 s line gaps. _Needs: Python venv, Qwen3-TTS model downloads, ASR; ffmpeg_  
  Path: `skills/papercut-explainer/papercut-voice`
- **voice-clear** [niche] (js-commit/video-editing-skills, MIT): Neural dereverb and denoise on Apple silicon, only on request. The compiled binary it needs is missing from this checkout. _Needs: Apple silicon Mac, macOS 15+, the clearlab binary, ffmpeg_  
  Path: `skills/js-commit-video-editing/voice-clear`
- **clean-audio** [unrated] (hassancs91/claude-youtube-editor, MIT): Voice/audio cleanup step of the AI Video Editor pipeline — diagnose a video's background noise, pick the right denoise method, and produce a cleaned master (voice isolated, levels preserved, video stream copied). Use when the user wants to "clean the audio / voice", "remove background noise", "denoise", "isolate voice", fix outdoor/room/water/hum/hiss noise, run ElevenLabs Voice Isolator or local RNNoise, A/B denoise  
  Path: `skills/hassancs91-youtube-editor/clean-audio`
- **sound-effects** [unrated] (Barty-Bart/motion-graphics, MIT): Add a measured sound pass to a motion-graphics video made with Claude Code (HyperFrames, Remotion, GSAP, Claude Motion or the motion-broll skill). Builds a cue list, checks the music's beat grid against the kick drums, lands cuts on the beat, places one real sound effect per cue from a bundled CC0 library, mixes to -16 LUFS with true peaks below -4 dBFS measured on the exported MP4, and proves it with frames, wavefor  
  Path: `skills/barty-bart-motion-graphics/sound-effects`
- **suggest-sfx** [unrated] (hassancs91/claude-youtube-editor, MIT): Step 4 of the AI Video Editor pipeline — the SFX pass. Analyze a video's beats + narration and propose tasteful sound effects synced to them, drawing from (and growing) a shared, reusable SFX library, then render an SFX-mixed audition preview. Use when the user wants to "add SFX / sound effects", "suggest sfx", "score the transitions", "sound-design this beat", generate/source sound effects, build or extend the sfx l  
  Path: `skills/hassancs91-youtube-editor/suggest-sfx`
- **vo-gapfill** [unrated] (js-commit/video-editing-skills, MIT): Fill an a-roll gap with a generated voiceover. Writes a short VO script in the speaker's own on-camera voice (from the take's transcript sidecar), has the user's text-to-speech service synthesize it (a cloned voice if they have one; through its website in the Chrome extension or its API), tightens the TTS pauses to YouTube pacing, files the clip under the project's audio folder, and inserts it into the DaVinci Resolv  
  Path: `skills/js-commit-video-editing/vo-gapfill`

## Color & finishing (6)

- **colour-grade** [core] (vidmoat/skills, Apache-2.0): A balance-match-look workflow with concrete lift/gain and contrast values for named looks. _Needs: Vidmoat setColor (numbers portable)_  
  Path: `skills/vidmoat/colour-grade`
- **colourist** [core] (vidmoat/skills, Apache-2.0): A specialist brief covering order, the skin line, faceLuma limits and an acceptance render. _Needs: Vidmoat tools; any grading tool_  
  Path: `skills/vidmoat/colourist`
- **finishing-pro** [core] (Viprasol-Tech/claude-video-editing-skills, MIT): The finishing order (lock → correct → match → look → mix → legal → encode → QC) with numbers. _Needs: video-studio-core, Python, ffmpeg_  
  Path: `skills/viprasol-video-studio/finishing-pro`
- **stabilize-clips** [core] (js-commit/video-editing-skills, MIT): A measured, gated two-pass vid.stab workflow with a crop budget and revert gate. _Needs: ffmpeg with vid.stab, Python_  
  Path: `skills/js-commit-video-editing/stabilize-clips`
- **color-motion** [useful] (iart-ai/motion-design-skills, MIT): Palette, OKLCH gradient interpolation and the Rec.709/sRGB/QuickTime gamma-shift diagnosis with colour-tagged export advice. _Needs: After Effects or browser/Playwright for checks_  
  Path: `skills/iart-motion-design/color-motion`
- **film-editor** [unrated] (vidmoat/skills, Apache-2.0): Film Editor specialist, consulted for a cutting plan: where to cut, how long to hold, J/L cuts, match on action. Use when the user tags @film-editor or wants an editor's review of why a scene does not flow.  
  Path: `skills/vidmoat/film-editor`

## FFmpeg & NLE tooling (Resolve, FCP XML) (20)

- **editor-handoff** [core] (Viprasol-Tech/claude-video-editing-skills, MIT): An NLE turnover package: EDL, FCPXML 1.10, OTIO, 4444 alpha, a README template. _Needs: video-studio-core, ffmpeg_  
  Path: `skills/viprasol-video-studio/editor-handoff`
- **fcp-xml** [core] (roysahar11/agentic-video-editing-collab, MIT): The deepest guide to generating Premiere-ready xmeml v5 from OTIO, with fixes for link, scale, speed and format defaults. _Needs: Python 3.9-3.13, OpenTimelineIO(+Plugins), Premiere/Resolve to import_  
  Path: `skills/roysahar-editing-collab/fcp-xml`
- **ffmpeg-editing** [core] (roysahar11/agentic-video-editing-collab, MIT): Accurate pitfalls (setpts+fps, concat filter vs demuxer, drawbox iw/ih, silent 0-frame failures, trim+setpts) and a preview-render pattern. _Needs: ffmpeg, ffprobe (full build for text filters)_  
  Path: `skills/roysahar-editing-collab/ffmpeg-editing`
- **ffmpeg** [useful] (digitalsamba/agent-video-toolkit, MIT): Cookbook of everyday FFmpeg commands (GIF to MP4, resize/pad/crop, CRF compression, audio extraction) aimed at preparing Remotion assets. _Needs: ffmpeg_  
  Path: `skills/digitalsamba-agent-video-toolkit/ffmpeg`
- **ffmpeg-skill** [useful] (kajisho5/ffmpeg-skill, MIT): One npm CLI that handles trim, join, reframe, captions, loudness, platform presets and self-checks in one call, but it tells the agent to skip verification. _Needs: Node/npx, ffmpeg, an optional speech model via setup_  
  Path: `skills/kajisho5-ffmpeg/ffmpeg-skill`
- **render-davinci-video** [useful] (Forward-Future/alexs-davinci-editing-skills, MIT): Render and verify discipline. _Needs: DaVinci Resolve_  
  Path: `skills/forward-future-davinci/render-davinci-video`
- **resolve-export-draft** [useful] (js-commit/video-editing-skills, MIT): Renders a numbered 1080p H.264 draft from Resolve, or teaches the Deliver page. _Needs: Resolve Studio for scripting; free version manual_  
  Path: `skills/js-commit-video-editing/resolve-export-draft`
- **video-rotation-fix** [useful] (roysahar11/agentic-video-editing-collab, MIT): Detect and bake Display Matrix rotation with visual verification before batch work. _Needs: ffmpeg, ffprobe_  
  Path: `skills/roysahar-editing-collab/video-rotation-fix`
- **after-effects** [niche] (aedev-tools/adobe-agent-skills, Apache-2.0): Drives Adobe After Effects through ExtendScript/JSX scripts to query or change comps, layers, keyframes, expressions and renders. _Needs: Adobe After Effects (paid), Node 22+, AE scripting-write preference enabled_  
  Path: `skills/aedev-after-effects/after-effects`
- **broll-shot-export** [niche] (erduo1998-cell/erduo-broll-loop-engineering, MIT): Legacy export that cuts requested shot windows out of a verified master with ffmpeg and verifies each with ffprobe and full decode. _Needs: ffmpeg/ffprobe_  
  Path: `skills/erduo-broll-loop/broll-shot-export`
- **cassette-video-edit** [niche] (Cassette-Editor/oh-my-cassette, MIT): Thin wrapper that hands the user's edit requests verbatim to the Cassette desktop app's MCP server (trim, caption, retime, export) and relays its results. _Needs: Cassette desktop app + signed-in account (third-party service), cassette MCP server_  
  Path: `skills/cassette-oh-my-cassette/cassette-video-edit`
- **chatgpt-video-editing-setup** [niche] (Jaycheng1103/chatgpt-video-editing-skills, MIT): Guided installer/checker for the above workflow: ElevenLabs MCP, HyperFrames skills, Agent Reach, video-use, fonts, key file. _Needs: npx/network installs, ElevenLabs account, Node 22+_  
  Path: `skills/jaycheng-video-editing/chatgpt-video-editing-setup`
- **clean-davinci-dialogue** [niche] (Forward-Future/alexs-davinci-editing-skills, MIT): Four-step Fairlight dialogue prep. _Needs: DaVinci Resolve, a driver_  
  Path: `skills/forward-future-davinci/clean-davinci-dialogue`
- **ffmpeg** [niche] (soyenriquerocha/editor-pro-max, MIT): A filter and codec lookup table, only skimmed. _Needs: ffmpeg_  
  Path: `skills/enriquerocha-editor-pro-max/ffmpeg`
- **ffmpeg-gif** [niche] (roysahar11/agentic-video-editing-collab, MIT): A tuned two-pass palette GIF recipe with size targets. _Needs: ffmpeg_  
  Path: `skills/roysahar-editing-collab/ffmpeg-gif`
- **ffmpeg-to-resolve** [niche] (js-commit/video-editing-skills, MIT): A one-way conversion of an ffmpeg recipe into a Resolve timeline with an SSIM verify gate. _Needs: Resolve Studio 21.2+, the talking-head-ffmpeg recipe skill, numpy_  
  Path: `skills/js-commit-video-editing/ffmpeg-to-resolve`
- **openstoryline-install** [niche] (FireRedTeam/FireRed-OpenStoryline, Apache-2.0): Installs OpenStoryline from source: venv, pip requirements, model and asset downloads via wget, config.toml API-key fields. _Needs: git, Python 3.11+, ffmpeg, wget, unzip, large downloads_  
  Path: `skills/firered-openstoryline/openstoryline-install`
- **remotion-render** [niche] (soyenriquerocha/editor-pro-max, MIT): Renders TSX to MP4 through a third-party service (inference.sh `infsh`); only simple examples; redundant if Remotion is local. _Needs: infsh CLI + account, network (see RED FLAGS)_  
  Path: `skills/enriquerocha-editor-pro-max/remotion-render`
- **archive-project** [unrated] (js-commit/video-editing-skills, MIT): Archive a finished video project off the working drive. LEAN (the default) keeps only the finals and thumbnails (plus reusable b-roll, harvested into the library first) and deletes the project folder; KEEP moves the cleaned, self-contained project (footage, Resolve .drp export, ffmpeg recipes repointed) to the archive drive or NAS; RECIPE keeps an ffmpeg-built video's master plus its JSON recipe and the camera origin  
  Path: `skills/js-commit-video-editing/archive-project`
- **chengfeng-export** [unrated] (Agentchengfeng/chengfeng-videocut-skills, Apache-2.0): Burns the finished talking-head edit into one mp4: ledger-based cuts, push-ins, subtitles and HTML visual layers rendered together.  
  Path: `skills/agentchengfeng-videocut/chengfeng-export`

## Motion graphics & programmatic video (86)

- **hyperframes** [core] (nateherkai/herk-edit-kit, MIT): Rules for HTML+GSAP video compositions: data-attribute contract, layout-before-animation, hard visual-identity gate, scene-transition law, captions/typography/motion principles, 8 named visual styles, palettes. _Needs: Node ≥22, FFmpeg, hyperframes CLI, GSAP (CDN)_  
  Path: `skills/nateherk-edit-kit/hyperframes`
- **motion-graphics** [core] (js-commit/video-editing-skills, MIT): Full plan→approve→build→still-check→render→place workflow for HTML overlay graphics synced to speaker words; strong look/anti-template rules; transparent panel export. _Needs: Python3, Chromium-family browser, ffmpeg, sibling `talking-head-ffmpeg` skill (not in my cluster)_  
  Path: `skills/js-commit-video-editing/motion-graphics`
- **remotion-best-practices** [core] (soyenriquerocha/editor-pro-max, MIT): Official-style Remotion API cheat sheet (sequencing, transitions, captions, fonts, audio, parameters, 3D, maps, Lottie etc., ~40 rule files). _Needs: Remotion project, Mediabunny; optional ElevenLabs/Mapbox_  
  Path: `skills/enriquerocha-editor-pro-max/remotion-best-practices`
- **remotion-motion-graphics** [core] (haidrrrry/claude-remotion-skill, MIT): Strongest "anti-generic" Remotion rule set with 10 non-negotiables, theme.ts, copy-paste component library (entrance, stagger, word reveal, bg mesh, grade, grain, Ken Burns, counter, exits, parallax, transitions, SFX sync, captions), design rules, loudness procedure and verify loop. _Needs: Node, remotion (+@remotion/captions/transitions/motion-blur), Chromium, ffmpeg_  
  Path: `skills/haidrrrry-remotion/remotion-motion-graphics`
- **video-shotcraft** [core] (Vincentwei1021/video-shotcraft, Apache-2.0): 124 shot recipe cards with tuned demo TSX, 8-stage pipeline, aesthetic R/Q/S/C/P rules from real feedback, beat-sync & sound methodology, workbench, independent subagent review; large and Chinese-language. _Needs: Node/Remotion (+three/@react-three/fiber for some demos), Chromium, ffmpeg, python+librosa for beat analysis, Freesound for SFX; optional jianying/upload-post_  
  Path: `skills/vincentwei-video-shotcraft/video-shotcraft`
- **after-effects** [useful] (iart-ai/motion-design-skills, MIT): After Effects expressions, MOGRT/Essential Graphics, Lottie export and codec/alpha/black-background export recipes (ProRes vs H.264 via Media Encoder). _Needs: Adobe After Effects (paid), Media Encoder_  
  Path: `skills/iart-motion-design/after-effects`
- **animation-principles** [useful] (iart-ai/motion-design-skills, MIT): Timing, easing, stagger and anticipation rules with concrete ms ranges and cubic-bezier values for natural-feeling motion. _Needs: none (guidance)_  
  Path: `skills/iart-motion-design/animation-principles`
- **brand-guardian** [useful] (vidmoat/skills, Apache-2.0): Brand-token audit workflow (collapse to roles/scale/duration tokens, one accent per frame, one brand moment). _Needs: none (applies anywhere)_  
  Path: `skills/vidmoat/brand-guardian`
- **broll-master-build** [useful] (erduo1998-cell/erduo-broll-loop-engineering, MIT): Lead/chapter-builder role that authors HyperFrames HTML compositions for 5-8-shot B-roll chapters from an SRT and design, one file per render target. _Needs: Node, pinned HyperFrames toolchain, the parent erduo pipeline scripts_  
  Path: `skills/erduo-broll-loop/broll-master-build`
- **chart-animation** [useful] (iart-ai/motion-skills, MIT): Turns CSV data into bar-chart races, line reveals and counters with pacing rules (intro hold, per-row timing, final hold) and batch rendering. _Needs: Node, headless browser, ffmpeg_  
  Path: `skills/iart-motion-skills/chart-animation`
- **gsap** [useful] (nateherkai/herk-edit-kit, MIT): Compact GSAP reference (tween/timeline/stagger/position params) plus typewriter and audio-visualizer effects with an audio-data extraction script. _Needs: GSAP, python for extract-audio-data.py (optional)_  
  Path: `skills/nateherk-edit-kit/gsap`
- **hyperframes-cli** [useful] (nateherkai/herk-edit-kit, MIT): Command reference for init/lint/preview/render/transcribe/tts/doctor. _Needs: Node ≥22, FFmpeg, Chrome, npx network (hyperframes package)_  
  Path: `skills/nateherk-edit-kit/hyperframes-cli`
- **hyperframes-video-beats** [useful] (nateherkai/herk-edit-kit, MIT): Beat-type decisions (paper takeover vs glass lower-third), coverage gaps, timing to transcript anchors _Needs: HyperFrames project, Node_  
  Path: `skills/nateherk-edit-kit/hyperframes-video-beats`
- **kinetic-typography** [useful] (iart-ai/kinetic-typography-skills, MIT): Animated headline and caption reveal recipes (line/word/char split, blur-in, variable-font weight, text on path) in CSS, GSAP, Framer Motion and Remotion, with stagger and duration ranges. _Needs: Node, Remotion or GSAP_  
  Path: `skills/iart-kinetic-typography/kinetic-typography`
- **lower-thirds** [useful] (iart-ai/motion-skills, MIT): Renders animated name straps and corner bugs as transparent WebM or ProRes 4444 for OBS, Premiere, Resolve and Final Cut. _Needs: Node, headless browser, ffmpeg_  
  Path: `skills/iart-motion-skills/lower-thirds`
- **motion-art-direction** [useful] (iart-ai/motion-design-skills, MIT): Creative-direction layer that sets motion personality, energy, pacing and what to animate before technique choices. _Needs: none (guidance)_  
  Path: `skills/iart-motion-design/motion-art-direction`
- **motion-designer** [useful] (soyenriquerocha/editor-pro-max, MIT): Motion-design theory + video-spec template (12 principles, timing, hierarchy, camera, transitions, audio/SFX layering) to write scene-by-scene specs; numbers are rules of thumb. _Needs: none (spec writing)_  
  Path: `skills/enriquerocha-editor-pro-max/motion-designer`
- **motion-designer** [useful] (hughminhphan/motion-kit, MIT): Replaces default eased fade-ups with hand-shaped curves per property, durations from distance and weight, uneven staggers, and mostly cut-on text; ships a GSAP helper. _Needs: GSAP/HyperFrames or any web animation stack_  
  Path: `skills/hughminhphan-motion-kit/motion-designer`
- **motion-designer** [useful] (vidmoat/skills, Apache-2.0): Specialist brief: easing/overshoot/stagger numbers, reading-hold formula, type scale from canvas height, safe areas. _Needs: none to apply the numbers (platform-specific otherwise)_  
  Path: `skills/vidmoat/motion-designer`
- **production-motion** [useful] (vidmoat/skills, Apache-2.0): Rules for stills moves, hard-cut default, text timing, sound-on default, plus moves reference with usage stats. _Needs: Vidmoat commands_  
  Path: `skills/vidmoat/production-motion`
- **remotion-video** [useful] (iart-ai/motion-design-skills, MIT): Guide to building and rendering programmatic videos in React/Remotion with interpolate/spring, audio sync and per-record templated renders. _Needs: Node, Remotion, ffmpeg_  
  Path: `skills/iart-motion-design/remotion-video`
- **text-led-video** [useful] (vidmoat/skills, Apache-2.0): Silent text-card video: copy rules (2-6 words/card), reading timing, one entrance style, trailer pacing. _Needs: Vidmoat (portable ideas)_  
  Path: `skills/vidmoat/text-led-video`
- **video-design** [useful] (digitalsamba/agent-video-toolkit, MIT): Visual-design rules for video scenes: colour fields per act, five fixed type sizes, one data accent, two-line titles, phone-size floors, and a contact-sheet critique of the render. _Needs: Remotion project; toolkit's qc.py optional_  
  Path: `skills/digitalsamba-agent-video-toolkit/video-design`
- **video-plan-storyboard** [useful] (mg-studio-india/video-editing-skill, MIT): Transcript-timed storyboard.json with catalog-first beats, refs to evidence, SFX limits. _Needs: sibling video-pipeline engine (catalog.py, source-evidence.json)_  
  Path: `skills/mg-studio-pipeline/video-plan-storyboard`
- **video-watch** [useful] (mg-studio-india/video-editing-skill, MIT): Turns reference videos into numeric fingerprints; pace bands (<1.2 s frenetic, <2.5 fast, <5 moderate, <10 slow). _Needs: engine, ffmpeg_  
  Path: `skills/mg-studio-pipeline/video-watch`
- **website-to-hyperframes** [useful] (nateherkai/herk-edit-kit, MIT): URL → capture → DESIGN.md → SCRIPT → STORYBOARD → VO → build → validate pipeline with 10 techniques and storyboard rules (dense, asset-audited beats). _Needs: hyperframes CLI (capture, tts, transcribe), network, Python 3.10+ for Kokoro TTS_  
  Path: `skills/nateherk-edit-kit/website-to-hyperframes`
- **animated-explainer** [niche] (alisadiq-ai/favstash-ai-video-editing-skills, Apache-2.0): Fully animated no-camera reel style: locked voice, one hero card per spoken beat, word-lit line at top and an optional cartoon cursor character. _Needs: HyperFrames, ffmpeg, TTS (local voice or ElevenLabs, paid service)_  
  Path: `skills/favstash-film-looks/animated-explainer`
- **animated-infographic** [niche] (iart-ai/motion-skills, MIT): Designs an icon-and-number infographic and animates it in a staggered, hierarchy-led reveal. _Needs: Node, rendering stack_  
  Path: `skills/iart-motion-skills/animated-infographic`
- **anthropic** [niche] (artemnovitckii/claude-animation-skills, MIT): Generates a calm 'locked horizon' animation with hard-cut worlds and a serif title in the style of Anthropic launch films. Generation-only, no footage editing. _Needs: Node, ffmpeg, bundled kit (setup.sh downloads gsap/three deps), headless Chrome/WebGL_  
  Path: `skills/artemnovitckii-animation/anthropic`
- **article-highlights** [niche] (Liamrjohnston/remotion-motion-graphics-skill, MIT): Editorial article-highlight inserts with layered marker highlights, slow camera and mobile legibility checks. _Needs: Remotion, author's example assets_  
  Path: `skills/promptible-remotion-motion/article-highlights`
- **breakdown** [niche] (artemnovitckii/claude-animation-skills, MIT): Generates a 3D exploded-view product animation with leader lines and labels. Generation-only, no footage editing. _Needs: Node, ffmpeg, bundled kit (setup.sh downloads gsap/three deps), headless Chrome/WebGL_  
  Path: `skills/artemnovitckii-animation/breakdown`
- **broll-remotion-build** [niche] (erduo1998-cell/erduo-broll-loop-engineering, MIT): Opt-in Remotion variant of the chapter builder that authors deterministic compositions for assigned B-roll shots. _Needs: Node, project-local Remotion install, erduo pipeline scripts_  
  Path: `skills/erduo-broll-loop/broll-remotion-build`
- **cinematic-camera** [niche] (Liamrjohnston/remotion-motion-graphics-skill, MIT): Builds one continuous Remotion scene with a shared virtual camera, with a strict ban on neon/glow looks and a reference-review gate. _Needs: Remotion, author's approved-reference assets_  
  Path: `skills/promptible-remotion-motion/cinematic-camera`
- **countdown-video** [niche] (iart-ai/tiktok-video-skills, MIT): Frame-driven drift-free countdown (Remotion), digit reel/flip, loop background, verify by stills. _Needs: Remotion, Node_  
  Path: `skills/iart-tiktok/countdown-video`
- **dan-koe** [niche] (artemnovitckii/claude-animation-skills, MIT): Renders a Dan Koe-style black-and-white hairline tree/dot animation with two lowercase text lines as a reel. Generation-only, no footage editing. _Needs: Node, ffmpeg, bundled kit (setup.sh downloads gsap/three deps)_  
  Path: `skills/artemnovitckii-animation/dan-koe`
- **explainer-video-guide** [niche] (soyenriquerocha/editor-pro-max, MIT): Script formulas (PAS/BAB/feature spotlight), wpm and scene-length tables, music ducking; the production steps are AI-generation via infsh (Veo, Dia TTS) — only the script/pacing tables are portable. _Needs: infsh for the pipeline; none for the tables_  
  Path: `skills/enriquerocha-editor-pro-max/explainer-video-guide`
- **film-styles** [niche] (alisadiq-ai/favstash-ai-video-editing-skills, Apache-2.0): Catalog of 99 code-drawn film looks (whiteboard, cel anime, newsreel, isometric, etc.) as 9:16 reels or 16:9 explainers, generation-only. _Needs: Node/Python, HyperFrames, ffmpeg; locked voice (local or ElevenLabs)_  
  Path: `skills/favstash-film-looks/film-styles`
- **graph** [niche] (artemnovitckii/claude-animation-skills, MIT): Animates a minimal self-drawing line graph with a counting-up number from the user's real data points. Generation-only, no footage editing. _Needs: Node, ffmpeg, bundled kit (setup.sh downloads gsap/three deps)_  
  Path: `skills/artemnovitckii-animation/graph`
- **hyperframes-registry** [niche] (nateherkai/herk-edit-kit, MIT): Installing/wiring catalog blocks and components with `hyperframes add`. _Needs: hyperframes CLI + network to the registry (raw.githubusercontent heygen-com)_  
  Path: `skills/nateherk-edit-kit/hyperframes-registry`
- **javascript-animation** [niche] (iart-ai/motion-skills, MIT): Makes zero-asset animated films where every frame is drawn on an HTML canvas, rendered headlessly to MP4 and self-checked. _Needs: Node, headless browser, ffmpeg, image-capable model_  
  Path: `skills/iart-motion-skills/javascript-animation`
- **kurzgesagt** [niche] (artemnovitckii/claude-animation-skills, MIT): Generates a Kurzgesagt-style flat-vector space explainer shot with label tags and captions. Generation-only, no footage editing. _Needs: Node, ffmpeg, bundled kit (setup.sh downloads gsap/three deps)_  
  Path: `skills/artemnovitckii-animation/kurzgesagt`
- **layered-motion** [niche] (vidmoat/skills, Apache-2.0): After-Effects-style keyframed layer compositions (text animators, trim paths, expressions, lower-third recipe) in Vidmoat's engine; concepts transfer, commands don't. _Needs: Vidmoat_  
  Path: `skills/vidmoat/layered-motion`
- **logo-animation** [niche] (iart-ai/motion-design-skills, MIT): Guide to logo stingers, reveals and splash loops for web (SVG/Lottie), video and apps, with sound-logo sync. _Needs: Browser/Playwright; AE or Lottie optional_  
  Path: `skills/iart-motion-design/logo-animation`
- **low-poly** [niche] (artemnovitckii/claude-animation-skills, MIT): Generates a PS1/N64-style low-poly 3D train-platform short with pixel captions. Generation-only, no footage editing. _Needs: Node, ffmpeg, bundled kit (setup.sh downloads gsap/three deps), headless Chrome/WebGL_  
  Path: `skills/artemnovitckii-animation/low-poly`
- **map-route** [niche] (artemnovitckii/claude-animation-skills, MIT): Generates a 3D map animation with a self-drawing route, dropping pin and ETA card. Generation-only, no footage editing. _Needs: Node, ffmpeg, bundled kit (setup.sh downloads gsap/three deps), headless Chrome/WebGL_  
  Path: `skills/artemnovitckii-animation/map-route`
- **minecraft** [niche] (artemnovitckii/claude-animation-skills, MIT): Generates a Minecraft-style voxel house-building animation with pixel-font caption. Generation-only, no footage editing. _Needs: Node, ffmpeg, bundled kit (setup.sh downloads gsap/three deps), headless Chrome/WebGL_  
  Path: `skills/artemnovitckii-animation/minecraft`
- **minimalistic-graphics** [niche] (artemnovitckii/claude-animation-skills, MIT): Generates a black-and-white line-art steps-and-dot animation with two lowercase lines. Generation-only, no footage editing. _Needs: Node, ffmpeg, bundled kit (setup.sh downloads gsap/three deps)_  
  Path: `skills/artemnovitckii-animation/minimalistic-graphics`
- **motion-background** [niche] (iart-ai/motion-design-skills, MIT): Recipes for looping animated backgrounds (CSS mesh, GLSL shader, particle constellations) with reduced-motion handling. _Needs: Browser/Three.js, Playwright for frame checks_  
  Path: `skills/iart-motion-design/motion-background`
- **motion-graphics** [niche] (Liamrjohnston/remotion-motion-graphics-skill, MIT): Intake, asset research and build-authorisation gate (promptible-gate.mjs) for Instagram 4:3 inserts and 9:16 motion graphics. _Needs: Remotion, Node, web lookup of official product assets_  
  Path: `skills/promptible-remotion-motion/motion-graphics`
- **motion-graphics** [niche] (vidmoat/skills, Apache-2.0): How to place editable HTML motion components on a Vidmoat timeline. _Needs: Vidmoat API/agentWorkspace_  
  Path: `skills/vidmoat/motion-graphics`
- **motion-showreel** [niche] (nateherkai/herk-edit-kit, MIT): Method + reference breakdown for a 15 s brand showreel locked to a 128-129 BPM grid with HUD, chapters and flurry; includes beat/mix scripts. _Needs: Node 22, FFmpeg, hyperframes; paid Kie.ai/ElevenLabs keys optional_  
  Path: `skills/nateherk-edit-kit/motion-showreel`
- **moviepy** [niche] (digitalsamba/agent-video-toolkit, MIT): Puts deterministic, readable text (labels, captions, lower thirds) over AI-generated clips and builds short single-file Python ad spots with moviepy 2.x. _Needs: Python, moviepy, ffmpeg_  
  Path: `skills/digitalsamba-agent-video-toolkit/moviepy`
- **papercut-build** [niche] (0xS4N4TG/papercut-explainer, MIT): Scaffolds, builds (parallel scene agents) and renders a papercut episode in Remotion at 1080x1920, 30 fps. _Needs: Node 20+, Remotion, ffmpeg, Chrome, image tool for transparent PNGs, parallel sub-agents_  
  Path: `skills/papercut-explainer/papercut-build`
- **playwright-recording** [niche] (digitalsamba/agent-video-toolkit, MIT): Records scripted browser interactions as video with Playwright for use as demo footage in Remotion pieces. _Needs: Node, Playwright + Chromium_  
  Path: `skills/digitalsamba-agent-video-toolkit/playwright-recording`
- **ps2** [niche] (artemnovitckii/claude-animation-skills, MIT): Generates a PS2-era open-world game scene with HUD, wanted stars and neon fog. Generation-only, no footage editing. _Needs: Node, ffmpeg, bundled kit (setup.sh downloads gsap/three deps), headless Chrome/WebGL_  
  Path: `skills/artemnovitckii-animation/ps2`
- **remotion** [niche] (digitalsamba/agent-video-toolkit, MIT): Toolkit-specific Remotion add-ons: shared components (backgrounds, vignette, PiP narrator, split screen) and custom transitions such as glitch, RGB split, zoom blur and light leak. _Needs: Remotion project with the toolkit's lib/components_  
  Path: `skills/digitalsamba-agent-video-toolkit/remotion`
- **remotion-best-practices** [niche] (digitalsamba/agent-video-toolkit, MIT): Router that points to Remotion's official create-project, markup and elements reference pages and tells the agent not to touch user settings. _Needs: Remotion, Node_  
  Path: `skills/digitalsamba-agent-video-toolkit/remotion-best-practices`
- **repo-launch-video** [niche] (iart-ai/motion-skills, MIT): Builds a 15-30 s launch video and README GIF for a software repo using only facts the repo states, avoiding slide-deck look. _Needs: Node, rendering stack, the repository_  
  Path: `skills/iart-motion-skills/repo-launch-video`
- **roblox** [niche] (artemnovitckii/claude-animation-skills, MIT): Generates a Roblox-style blocky 3D 'floor is lava' classroom animation with one-word captions. Generation-only, no footage editing. _Needs: Node, ffmpeg, bundled kit (setup.sh downloads gsap/three deps), headless Chrome/WebGL_  
  Path: `skills/artemnovitckii-animation/roblox`
- **sims** [niche] (artemnovitckii/claude-animation-skills, MIT): Generates a Sims-style 2004 life-sim game scene (cutaway house, need bars, pop-up message) as a reel. Generation-only, no footage editing. _Needs: Node, ffmpeg, bundled kit (setup.sh downloads gsap/three deps), headless Chrome/WebGL_  
  Path: `skills/artemnovitckii-animation/sims`
- **style-library** [niche] (nateherkai/herk-edit-kit, MIT): Pointer skill to reuse a local motion-card style library (registry.json, tokens); the library files themselves are NOT in this folder. _Needs: the style-library/ catalog and scripts (absent here)_  
  Path: `skills/nateherk-edit-kit/style-library`
- **terminal-inserts** [niche] (Liamrjohnston/remotion-motion-graphics-skill, MIT): Authentic, restrained terminal-window insert clips for AI/dev videos with format and background intake and no glow. _Needs: Remotion, motion-graphics gate script_  
  Path: `skills/promptible-remotion-motion/terminal-inserts`
- **vox** [niche] (artemnovitckii/claude-animation-skills, MIT): Generates a Vox-style paper-collage stop-motion explainer shot with halftone cut-outs and highlighter headline. Generation-only, no footage editing. _Needs: Node, ffmpeg, bundled kit (setup.sh downloads gsap/three deps), headless Chrome/WebGL_  
  Path: `skills/artemnovitckii-animation/vox`
- **zach-3d-films** [niche] (artemnovitckii/claude-animation-skills, MIT): Alias that just points to the zach-d-films skill. Generation-only, no footage editing. _Needs: same as zach-d-films_  
  Path: `skills/artemnovitckii-animation/zach-3d-films`
- **zach-d-films** [niche] (artemnovitckii/claude-animation-skills, MIT): Generates a 3D cartoon 'what if' explainer short in three.js with slow-motion impacts, whip cuts and 1-3 word captions. Generation-only, no footage editing. _Needs: Node, ffmpeg, Playwright, Python venv + ~1 GB local voice/ASR models_  
  Path: `skills/artemnovitckii-animation/zach-d-films`
- **chengfeng-visual** [unrated] (Agentchengfeng/chengfeng-videocut-skills, Apache-2.0): Adds visuals to a cut talking-head video: HTML overlay layers on screen recordings (circle key points, full-screen animations, push-ins), bound to subtitle screens and previewed frame by frame.  
  Path: `skills/agentchengfeng-videocut/chengfeng-visual`
- **explainer-default** [unrated] (Barty-Bart/motion-graphics, MIT): Make a clean 45–90 second product demo video for any software product, rendered from code to MP4 with music. Airy light canvas, short centred lines the camera pushes into, the product's own UI rebuilt and shown up close as it is used (typing, results, tables, clicks), integrations, and a logo close. Use when someone wants a product demo, launch video, feature walkthrough or "how it works" video for an app, SaaS or to  
  Path: `skills/barty-bart-motion-graphics/explainer-default`
- **explainer-engaging** [unrated] (Barty-Bart/motion-graphics, MIT): Make a 10–30 second continuous-shot explainer for any product, rendered from code to MP4 with sound. One hero element (a ball, a cursor, a file, a message) travels through the product's workflow laid out as stations on one big canvas; the camera follows it, each station reacts as it passes, then the camera pulls out to reveal the whole journey. Use when someone wants an engaging, story-driven, one-take explainer or a  
  Path: `skills/barty-bart-motion-graphics/explainer-engaging`
- **explainer-high-energy** [unrated] (Barty-Bart/motion-graphics, MIT): Make a 12–20 second high-energy motion-graphics promo for any product, rendered from code to MP4 with synthesised music. Fast beat-locked scene changes, kinetic typography, a shape that carries across every transition, a HUD frame. Use when someone wants a hype reel, teaser, launch sting or showreel-style promo for a product, app or brand.  
  Path: `skills/barty-bart-motion-graphics/explainer-high-energy`
- **fake-screencast** [unrated] (hassancs91/claude-youtube-editor, MIT): Turn static SCREENSHOTS into a simulated screen recording (TSX) — a fake screencast with an animated cursor that eases to targets and clicks, a browser URL bar that updates per page, hard-cut navigations, in-page filter crossfades, smooth scroll, and a ken-burns zoom onto the payoff. Use when a beat needs to show a walkthrough of a web app / dashboard / settings page and you'd rather build it from screenshots than ge  
  Path: `skills/hassancs91-youtube-editor/fake-screencast`
- **figma** [unrated] (heygen-com/hyperframes, Apache-2.0): Bring Figma into a HyperFrames video - rendered assets, brand tokens, components, storyboard frames as reconstructed motion (frames read as states, not slides), shaders and connector-assisted motion. Use when the person asks to use a Figma design, frame, logo or brand in a video; a bare figma.com link is not that ask.  
  Path: `skills/heygen-hyperframes/figma`
- **hyperframes** [unrated] (heygen-com/hyperframes, Apache-2.0): Read first to make, edit, animate or render any video with HyperFrames (HTML rendered to video), including launch films, explainers, music videos, charts, maps, vertical clips, title cards, captions and overlays. Holds the render contract, the work loop and what each kind of video needs.  
  Path: `skills/heygen-hyperframes/hyperframes`
- **hyperframes-cli** [unrated] (heygen-com/hyperframes, Apache-2.0): HyperFrames CLI - scaffold, check frames, edit timelines, preview, render, share and project history; read JSON and recover from failures.  
  Path: `skills/heygen-hyperframes/hyperframes-cli`
- **hyperframes-registry** [unrated] (heygen-com/hyperframes, Apache-2.0): About 450 ready-made HyperFrames blocks and components installed as editable source - transitions, overlays, titles, kinetic type, captions, charts, map overlays, 3D, camera moves. Use it before hand-building any named visual (CRT scanlines, glitch, film grain, a chart); also for hyperframes add and catalog.  
  Path: `skills/heygen-hyperframes/hyperframes-registry`
- **ian-xiaohei-svg-motion** [unrated] (Agentchengfeng/chengfeng-videocut-skills, Apache-2.0): Creates hand-drawn HTML/SVG motion illustrations for scripts, articles and storyboard scenes.  
  Path: `skills/agentchengfeng-videocut/ian-xiaohei-svg-motion`
- **make-tsx** [unrated] (hassancs91/claude-youtube-editor, MIT): Step 2 of the AI Video Editor pipeline — build the visual beats (Remotion TSX shots) over a project's master cut and bake a composited preview. Use when the user wants to add/edit overlays or full-screen animation segments, "make a shot / beat", implement an edit plan or a v2 update, retime a beat to the narration, re-render shots, or re-bake the video-N preview in this repo. Covers reading the plan + edited-transcri  
  Path: `skills/hassancs91-youtube-editor/make-tsx`
- **media-use** [unrated] (heygen-com/hyperframes, Apache-2.0): Get or make any media for a HyperFrames video - music, sound effects, images, icons, logos, voiceover, avatar and generated video, transcripts, cutouts, colour grades and looks - with HeyGen or free local tools, and mix placed audio. Also for footage that looks dark, flat or dull, or should be stylized or hidden.  
  Path: `skills/heygen-hyperframes/media-use`
- **motion-broll** [unrated] (Barty-Bart/motion-graphics, MIT): Turn a talking-head video and its transcript into motion-graphic B-roll timed to the speaker's words, in a continuous one-shape style (one element that morphs and never cuts, driven by a cursor, spring motion). Use when someone gives a video (and ideally a transcript) and asks for motion graphics, B-roll, animated cutaways or overlays.  
  Path: `skills/barty-bart-motion-graphics/motion-broll`
- **motion-doctrine** [unrated] (heygen-com/hyperframes, Apache-2.0): GATEWAY — load FIRST before composing any HyperFrames animation or video. The high-level motion law that makes a multi-scene video feel like ONE continuous camera move instead of a stack of independently-animated slides. Covers the vector law (how you exit determines how you enter, incl. the Z scale-sign rule), the film's current, carrier elements, causal motion, the Seam Gate (build-gate enforcement), the ban on idl  
  Path: `skills/heygen-hyperframes/motion-doctrine`
- **object-separation** [unrated] (Barty-Bart/motion-graphics, MIT): Separate a person, product or hand from the background in a video, on the user's own computer with SAM 2. Scans the machine first to pick the right model size, then outputs the same video with the separated subject highlighted in green, plus frame-by-frame masks. Use when someone wants to separate, isolate, cut out or rotoscope something in a video.  
  Path: `skills/barty-bart-motion-graphics/object-separation`
- **papercut-storyboard** [unrated] (0xS4N4TG/papercut-explainer, MIT): Storyboard a papercut script before any code. Writes the Camera / Cut table, one block per scene with frame-level events on each stressed word, the SFX plan and the proof beat. Use for "storyboard this script" or "plan the camera moves and cuts".  
  Path: `skills/papercut-explainer/papercut-storyboard`
- **remotion-to-hyperframes** [unrated] (heygen-com/hyperframes, Apache-2.0): Bring existing video code or footage into HyperFrames and verify it frame by frame against the original - Remotion first, also Motion Canvas, Lottie, Three.js, p5.js, canvas or plain HTML/CSS animation, or renders from Manim, After Effects or Blender. Use to port, convert, migrate or reuse work made with another tool.  
  Path: `skills/heygen-hyperframes/remotion-to-hyperframes`
- **reverse-any-video** [unrated] (heygen-com/hyperframes, Apache-2.0): Rebuild any video file as an editable HyperFrames project - motion graphics, talking heads, live action or AI-generated footage - checked against the original frame by frame. Use to reverse, recreate, remake, replicate or copy a video, or 「复刻这个视频」「照着这个视频做一个」.  
  Path: `skills/heygen-hyperframes/reverse-any-video`
- **slideshow** [unrated] (heygen-com/hyperframes, Apache-2.0): Build a HyperFrames slideshow to present live - slides, fragment reveals, branching hotspots and presenter mode with speaker notes, served by `hyperframes present` - or turn an existing page into one. Use when the person wants a deck or presentation rather than a rendered video.  
  Path: `skills/heygen-hyperframes/slideshow`
- **vidtsx-2d-generator** [unrated] (hassancs91/claude-youtube-editor, MIT): Generate production-ready 2D TSX video files for VidTSX (Remotion-based) from a shot, scene, or video description. Use whenever the user wants to create or generate a VidTSX video, a 2D TSX shot or scene, an animated clip, title card, or rendered motion graphic — including when they describe a visual animation they want built, or say "make a shot", "build this scene", "generate the TSX", or "turn this into a video".   
  Path: `skills/hassancs91-youtube-editor/vidtsx-2d-generator`
- **vox** [unrated] (Melvynx/video-agent-skills, MIT): Turns one photo into a cinematic paper-collage animation in the style of Vox explainer documentaries (halftone cut-outs with a white scissor border, torn paper, aged paper grain, stop-motion moves, slow camera push-in). Codex generates the paper layers with the user's ChatGPT plan, the real photo is cut out and printed as halftone by code, an HTML page animates everything and is captured to an MP4 (1080x1920 by defau  
  Path: `skills/melvynx-video-agent/vox`

## Hooks, titles, thumbnails & strategy (18)

- **editing-coach** [core] (js-commit/video-editing-skills, MIT): Teaching skill with accurate editing fundamentals, audio levels, YouTube render settings, color basics _Needs: none (Resolve optional; contact_sheet/loudness scripts use ffmpeg)_  
  Path: `skills/js-commit-video-editing/editing-coach`
- **storytelling-hooks** [core] (yaxeen/storytelling-skills, MIT): Six psychology levers, three hook layers, pattern bank and bookend/CTA technique. _Needs: nothing (markdown)_  
  Path: `skills/yaxeen-storytelling/storytelling-hooks`
- **viral-hooks** [core] (rediumvex/viral-hooks-skill, MIT): 100 fill-in hook formulas by 10 psychology triggers with a 3-hook output pattern. _Needs: nothing (markdown)_  
  Path: `skills/rediumvex-viral-hooks/viral-hooks`
- **write-script** [core] (alisadiq-ai/favstash-ai-video-editing-skills, Apache-2.0): Writes short-form hooks and scripts: locks one viewer, builds 5-second openings (hook, super hook, open loop), shared body with re-hooks, pacing numbers, and a hook-checker script. _Needs: Python for script_check.py; optional FavStash for references_  
  Path: `skills/favstash-film-looks/write-script`
- **youtube-thumbnails** [core] (js-commit/video-editing-skills, MIT): The thorough real-footage thumbnail workflow with safe zones and a privacy pass. _Needs: ffmpeg, Pillow (optional), Python_  
  Path: `skills/js-commit-video-editing/youtube-thumbnails`
- **titles** [useful] (vidmoat/skills, Apache-2.0): Title/lower-third/end-card rules: hold formula, role minimums, entrance/exit durations, kinetic type presets. _Needs: Vidmoat commands (rules portable)_  
  Path: `skills/vidmoat/titles`
- **video-storytelling** [useful] (nateherkai/herk-edit-kit, MIT): Design philosophy for the visual layer (persistent world, spotlight, open loops, token discipline); good rules, heavy HyperFrames build assumptions _Needs: HyperFrames + GSAP, Node, Playwright, python generators_  
  Path: `skills/nateherk-edit-kit/video-storytelling`
- **video-structure-analyzer** [useful] (sharon-laicc/viral-video-decomposer, MIT): Breaks a viral short video, link or transcript into a shot-by-shot table, mechanism analysis, reusable structure and a JSON brief for downstream generation agents, with a fixed HTML report style. _Needs: video/link/screenshots or transcript; ffmpeg for frames_  
  Path: `skills/sharonlaicc-viral-decomposer/video-structure-analyzer`
- **youtube-release** [useful] (js-commit/video-editing-skills, MIT): Loudness check/fix, titles, description + chapters, paste sheet; never uploads _Needs: ffmpeg, Python; Resolve optional_  
  Path: `skills/js-commit-video-editing/youtube-release`
- **channel-formula** [niche] (yaxeen/storytelling-skills, MIT): Extracts a channel's winning formula from winners/flops into a private profile _Needs: channel analytics data_  
  Path: `skills/yaxeen-storytelling/channel-formula`
- **papercut-hook** [niche] (0xS4N4TG/papercut-explainer, MIT): Writes a SAY/WRITE/SHOW/ALIGN hook, scores five variants on six checks and sets the frame-0 title and motion out of the hook. _Needs: none beyond the papercut project_  
  Path: `skills/papercut-explainer/papercut-hook`
- **papercut-script** [niche] (0xS4N4TG/papercut-explainer, MIT): Researches facts and writes a 75-95 word script on a 10-beat spine with a banner fact track and staging table. _Needs: web fetch/search_  
  Path: `skills/papercut-explainer/papercut-script`
- **papercut-strategy** [niche] (0xS4N4TG/papercut-explainer, MIT): Picks topic, format, audience and comment-keyword funnel for a papercut reel, studies competitors and runs a post-publish autopsy. _Needs: web search; analytics screenshots_  
  Path: `skills/papercut-explainer/papercut-strategy`
- **studio-thumbnails** [niche] (js-commit/video-editing-skills, MIT): Drives YouTube Studio Ask Studio and Gemini in a browser for AI thumbnails. _Needs: Claude-in-Chrome, a signed-in YouTube channel and Gemini_  
  Path: `skills/js-commit-video-editing/studio-thumbnails`
- **titles-and-thumbnails** [niche] (yaxeen/storytelling-skills, MIT): Title formulas and thumbnail concepts; packaging not editing _Needs: none_  
  Path: `skills/yaxeen-storytelling/titles-and-thumbnails`
- **youtube** [niche] (adityaarsharma/youtube-marketing-skills, MIT): Router for a 21-command YouTube marketing suite (SEO metadata, hooks, thumbnail briefs, scripts, calendar, Shorts ideas), written for WordPress-plugin channels and always pulling live channel data first. _Needs: youtube-analytics MCP, DataForSEO (paid service), optional WordPress publishing credentials_  
  Path: `skills/adityaarsharma-youtube-marketing/youtube`
- **youtube-packaging** [unrated] (hassancs91/claude-youtube-editor, MIT): Generates click-optimized YouTube packaging — 3 thumbnail bets under one fixed title, engineered for YouTube's built-in A/B/C thumbnail test, plus a value-forward description, then renders the thumbnails as real images. Use this whenever you want to package a long-form video or turn a video idea into titles and thumbnails. Triggers include how would you package this, title ideas for, thumbnail concept, package this v  
  Path: `skills/hassancs91-youtube-editor/youtube-packaging`
- **youtube-thumbnail** [unrated] (hassancs91/claude-youtube-editor, MIT): Dedicated YouTube thumbnail generator — interviews you for exactly the style elements you want (environment, text budget, extras, accent color), then renders high-contrast, vibrant, face-consistent thumbnails with Nano Banana Pro and verifies every frame before showing it. Use whenever you want to create, redo, or iterate thumbnail variants for a video — "make a thumbnail", "new version of B", "more realistic", "less  
  Path: `skills/hassancs91-youtube-editor/youtube-thumbnail`

## Genre-specific editors (29)

- **localise-dub** [useful] (Viprasol-Tech/claude-video-editing-skills, MIT): Translate and dub with time-fitting rules and honest limits. _Needs: video-studio-core, TTS, optional demucs_  
  Path: `skills/viprasol-video-studio/localise-dub`
- **seamless-loop** [useful] (vidmoat/skills, Apache-2.0): Invisible-seam loop rules. _Needs: Vidmoat Director API_  
  Path: `skills/vidmoat/seamless-loop`
- **fitness-video** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Workout reel structure, rep-based cutting, honest timers, claim restraint. _Needs: video-studio-core_  
  Path: `skills/viprasol-video-studio/fitness-video`
- **unboxing-cut** [niche] (js-commit/video-editing-skills, MIT): A sound-event-driven pacing system for ASMR unboxings. _Needs: ffmpeg, numpy, scipy, Pillow, the broll-library skill_  
  Path: `skills/js-commit-video-editing/unboxing-cut`
- **asmr-video** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): ASMR video editor for Claude: turns long trigger recordings (tapping, whispering, brushing, crinkles, roleplay, cooking sounds) into a calm, long-take ASMR video with untouched trigger audio, slow dissolves, no music and a quiet master, plus short vertical teasers. Use when the user says 'edit my ASMR video', 'make an ASMR cut', 'keep the tingles', 'no music, no cuts', 'sleep video', 'ASMR shorts from this', or hands  
  Path: `skills/viprasol-video-studio/asmr-video`
- **camera-ab-compare** [unrated] (js-commit/video-editing-skills, MIT): Build a DaVinci Resolve A/B camera-comparison video from a dump of photos and videos shot on two cameras/phones - identify which device shot each file from metadata, find matching pairs (same scene, same moment), pick the usable window in each take, lay them side-by-side on a 4K timeline with camera/lens titles and 2x punch-ins, then render. Use when asked to "compare cameras/phones", build a "side-by-side" or "A/B c  
  Path: `skills/js-commit-video-editing/camera-ab-compare`
- **concert-multicam** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): Concert and live-music multicam editor for Claude: lines up 2-4 camera angles of a gig, switches angles to follow the music, lays the board mix (or the best camera audio) under the picture, and delivers the full show, per-song files and vertical clips. Use when the user says 'edit my concert footage', 'multicam the gig', 'cut our live set', 'band live session video', 'recital video from two cameras', 'festival set',   
  Path: `skills/viprasol-video-studio/concert-multicam`
- **event-recap** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): Event recap editor for Claude: turns conference, launch, meetup, festival, workshop or party footage into a 60-120 s beat-cut recap with speaker soundbites, sponsor visibility and a 9:16 version, plus short speaker clips. Use when the user says 'make an event recap', 'aftermovie', 'highlight video of our conference', 'recap reel of the launch party', 'summit sizzle', 'cut a recap from these clips', or hands over a fo  
  Path: `skills/viprasol-video-studio/event-recap`
- **fashion-lookbook** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): Fashion lookbook and outfit-reel editor for Claude: cuts runway, studio or street-style footage on the beat into a 15-60 s lookbook with outfit-change transitions, product tags and prices, true-to-garment colour, in 9:16, 4:5 and 16:9. Use when the user says 'make a lookbook video', 'outfit transition reel', 'new collection video', 'fashion reel for my brand', 'GRWM outfits on the beat', 'product tags on each look',   
  Path: `skills/viprasol-video-studio/fashion-lookbook`
- **food-creator** [unrated] (vidmoat/skills, Apache-2.0): Food Creator specialist, consulted for recipe and cooking videos: the finished dish by 3 seconds, one action per shot, waits sped up 2 to 4 times, quantities and temperatures in both units, appetising colour without global hue shifts, and sizzle you can hear. Use when the user tags @food-creator or asks to edit a recipe, cooking or food video.  
  Path: `skills/vidmoat/food-creator`
- **gaming-editor** [unrated] (vidmoat/skills, Apache-2.0): Gaming Editor specialist, consulted to turn streams and gameplay into highlights, montages and vertical clips: moments found from audio and chat peaks, dead time cut, facecam layouts, voice above game audio, claim-safe music. Use when the user tags @gaming-editor or asks for stream highlights, gaming TikToks or a kill montage.  
  Path: `skills/vidmoat/gaming-editor`
- **gaming-vod** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): Gaming stream and VOD editor for Claude: mines a long Twitch / YouTube / Kick stream recording for the loudest, most chaotic moments, cuts each into a punchy 9:16 clip with facecam on top and gameplay below, word-pop captions, zooms and meme-timed sound effects, plus a 16:9 best-of. Use when the user says 'clip my stream', 'make TikToks from my VOD', 'gaming highlights', 'best moments of my stream', 'funny moments co  
  Path: `skills/viprasol-video-studio/gaming-vod`
- **highlight-reel** [unrated] (vidmoat/skills, Apache-2.0): Gaming, sports and action highlights: approach, impact, reaction, slowed impacts, a replay, best moment first. Use for gaming clips, stream highlights, match highlights, skate, racing or car edits.  
  Path: `skills/vidmoat/highlight-reel`
- **home-video** [unrated] (js-commit/video-editing-skills, MIT): Make a personal montage - vacation, family, pet, birthday or memorial video - from a pile of phone and camera clips. Finds the footage, picks the moments (from contact sheets, or in privacy mode from motion / sound numbers and the user's own picks only), plans a story scored with 2-3 mood-matched songs, renders a draft with one command (ffmpeg; a DaVinci Resolve timeline optional), measures every draft before the use  
  Path: `skills/js-commit-video-editing/home-video`
- **kids-content** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): Children's video editor for Claude: turns kids' songs, stories, simple lessons and family-channel footage into bright, simply cut 2-10 min videos and short clips with big sing-along captions at slow reading speed, repetition, friendly sound effects and safe, age-appropriate graphics. Use when the user says 'edit a kids video', 'nursery rhyme video', 'educational video for children', 'toddler learning video', 'sing-al  
  Path: `skills/viprasol-video-studio/kids-content`
- **lyric-video** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): Lyric-video editor: times every lyric line to the sung vocal (Whisper word timestamps, optionally on a Demucs vocal stem), shows each line with a karaoke fill as it is sung and the next line dimmed, over artwork, footage or a beat-reactive background, and delivers a 16:9 lyric video, a 9:16 chorus clip and an .srt of the lyrics. Use when the user says: lyric video, put the lyrics on screen, karaoke video, sing-along   
  Path: `skills/viprasol-video-studio/lyric-video`
- **memorial-tribute** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): Memorial and tribute video editor: arranges a life's photos and clips in a family-approved chronological arc (opening portrait, childhood, young adult, family, later years, closing portrait with dates), 4-7 s per photo with slow push-ins, gentle dissolves on musical phrases, a quiet licensed song, names and dates checked three times, and a glitch-free 16:9 master plus a loopable version for the venue. Use when the us  
  Path: `skills/viprasol-video-studio/memorial-tribute`
- **music-montage** [unrated] (vidmoat/skills, Apache-2.0): Edits led by a song: the track first, a thread through the photos and clips, density that follows it. Use for montages, travel or wedding recaps and reels set to a song (Director type montage_music); beat-sync owns the beat-grid mechanics.  
  Path: `skills/vidmoat/music-montage`
- **music-video** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): Music-video editor: syncs every performance take to the master track, builds a performance 'multicam' of takes, intercuts narrative footage, cuts on downbeats and phrase changes (varying every beat / every 2nd / every bar), uses speed ramps and flashes on hits, applies a heavy stylised grade, and delivers the 16:9 master plus 9:16 hook clips and clean/explicit versions. Use when the user says: edit my music video, cu  
  Path: `skills/viprasol-video-studio/music-video`
- **music-video-editor** [unrated] (vidmoat/skills, Apache-2.0): Music Video Editor specialist, consulted for a music video cut plan: a calculated beat grid, cuts on downbeats and phrases, density that follows the song. Use when the user tags @music-video-editor or asks for this specialist's plan.  
  Path: `skills/vidmoat/music-video-editor`
- **real-estate-editor** [unrated] (vidmoat/skills, Apache-2.0): Real Estate Editor specialist, consulted for property listing videos and walkthroughs: one walking order, 2 to 4 second shots, consistent room colour with real window views, spec and room captions, a branded cut plus an unbranded MLS cut, honest edits. Use when the user tags @real-estate-editor or asks for a listing or property tour video.  
  Path: `skills/vidmoat/real-estate-editor`
- **real-estate-tour** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): Real-estate tour editor for Claude: turns gimbal, drone and phone clips of a property into a 60-120 s walk-through ordered like a buyer's visit (exterior, entry, living, kitchen, bedrooms, amenities), with price/beds/baths cards, a branded version, an unbranded MLS version and a 20-30 s vertical reel. Use when the user says 'edit my listing video', 'property tour', 'real estate reel', 'MLS video', 'house tour for Ins  
  Path: `skills/viprasol-video-studio/real-estate-tour`
- **recipe-video** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): Recipe and food video editor for Claude: turns cooking footage (overhead steps, pours, sizzles, the finished dish) into a 30-60 s vertical recipe reel that opens on the money shot, shows ingredients with readable quantities, speeds through the process and ends on the taste, plus a longer YouTube version. Use when the user says 'edit my recipe video', 'cooking reel', 'food short', 'Tasty-style video', 'make my dish lo  
  Path: `skills/viprasol-video-studio/recipe-video`
- **regional-devotional** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): Devotional and regional-language video editor for Claude: turns bhajans, kirtans, aarti, satsang, katha, temple festivals, gurbani, qawwali and church or mosque recordings into respectful long-take films with large Indic-script lyrics or subtitles (Devanagari, Tamil, Telugu, Bengali, Gurmukhi, Gujarati, Kannada, Malayalam), plus WhatsApp-status-length verticals. Use when the user says 'edit this bhajan video', 'aarti  
  Path: `skills/viprasol-video-studio/regional-devotional`
- **sports-highlight** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): Sports highlight and recruiting-reel editor for Claude: finds the big moments in game footage from crowd and commentary peaks, orders them best-first or chronologically, adds freeze-frame spotlights on the athlete, a player ID card and a scoreboard, and cuts it to a high-energy track in 16:9 and 9:16. Use when the user says 'make a highlight reel from this match', 'recruiting video for my son', 'game highlights', 'be  
  Path: `skills/viprasol-video-studio/sports-highlight`
- **travel-cinematic** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): Cinematic travel film editor for Claude: turns trip footage, drone shots and phone clips into a music-led 1-3 min travel film and a 9:16 teaser, with match cuts, direction-matched whips, speed ramps, ambience under the music and a filmic grade. Use when the user says 'make a cinematic travel video', 'edit my trip footage', 'travel reel from my holiday', 'drone montage', 'Bali / Japan / Ladakh travel film', 'hotel or   
  Path: `skills/viprasol-video-studio/travel-cinematic`
- **wedding-filmmaker** [unrated] (vidmoat/skills, Apache-2.0): Wedding & Event Filmmaker specialist, consulted for wedding and event highlight films, teasers and vertical teasers: the couple's own words as the spine, cut to licensed music, slow motion only on peaks, true skin and an unclipped dress. Use when the user tags @wedding-filmmaker or asks for a wedding or event highlight video.  
  Path: `skills/vidmoat/wedding-filmmaker`
- **wedding-highlight** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): Wedding highlight editor for Claude: turns a day of wedding footage, photos, vows and speeches into a 3-5 min cinematic highlight film, a 60 s vertical teaser and a ceremony cut, cut on the music with the vows as the story spine. Western weddings, elopements, engagement and anniversary films. Use when the user says 'edit my wedding video', 'make a wedding highlight', 'wedding teaser for Instagram', 'cut our vows into  
  Path: `skills/viprasol-video-studio/wedding-highlight`
- **wedding-india** [unrated] (Viprasol-Tech/claude-video-editing-skills, MIT): Indian wedding film editor for Claude: sorts multi-day footage by event (Haldi, Mehndi, Sangeet, baraat, pheras or Nikah, vidaai, reception) and cuts a 3-7 min cinematic highlight, per-event 9:16 reels, a fast teaser and a long traditional film, with respectful ritual pacing and titles in Devanagari, Tamil, Gujarati or other Indic scripts. Use when the user says 'edit my shaadi video', 'Indian wedding highlight', 'ma  
  Path: `skills/viprasol-video-studio/wedding-india`

## Style presets (Viprasol look library) (48)

- **capture-style** [useful] (alisadiq-ai/favstash-ai-video-editing-skills, Apache-2.0): Measures reference videos (cuts/min, shot length, caption position, loudness, grade) and saves a reusable named style recipe for later edits. _Needs: Python 3.10+, OpenCV, ffmpeg, transcription; yt-dlp for reference downloads_  
  Path: `skills/favstash-film-looks/capture-style`
- **chapter-pro** [useful] (Viprasol-Tech/claude-video-editing-skills, MIT): Chapter cards, lower thirds, chapters.txt and end screen for 5-60 min YouTube videos; thin on craft numbers _Needs: video-studio-core, ffmpeg_  
  Path: `skills/viprasol-video-studio/chapter-pro`
- **clip-miner** [useful] (Viprasol-Tech/claude-video-editing-skills, MIT): Short skin and workflow outline for mining 20-60 s clips; superseded by clip-miner-pro. _Needs: video-studio-core_  
  Path: `skills/viprasol-video-studio/clip-miner`
- **hook-lab** [useful] (Viprasol-Tech/claude-video-editing-skills, MIT): A single hook treatment (flash, snap zoom, red circle) and a 3-variant A/B method; thin on theory. _Needs: video-studio-core_  
  Path: `skills/viprasol-video-studio/hook-lab`
- **ugc-ad-kit** [useful] (Viprasol-Tech/claude-video-editing-skills, MIT): Thin style skin for native-looking UGC ads (hook, callouts, end card). _Needs: video-studio-core, product PNG_  
  Path: `skills/viprasol-video-studio/ugc-ad-kit`
- **before-after** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Thin wipe-slider before/after skin. _Needs: video-studio-core_  
  Path: `skills/viprasol-video-studio/before-after`
- **bold-bounce** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Bold Bounce video-editing style for Claude: High-energy business captions: two huge words at a time bouncing in, green and yellow highlights, emoji hits. Use for business advice, sales, fitness, money, motivation: fast talkers. Turns a raw clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/bold-bounce`
- **chaos-stack** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Chaos Stack video-editing style for Claude: Sensory-overload 'brainrot' edit: one huge word at a time, snap zooms every second, flashes and emoji bursts. Use for Gen-Z humour, hot takes, fast stories, meme commentary. Turns a raw clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/chaos-stack`
- **cinematic-phone** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Cinematic Phone video-editing style for Claude: Phone footage graded like film: wide letterbox, teal-orange tone, a serif title card and quiet subtitles. Use for travel, lifestyle, vlogs, b-roll stories, mood pieces shot on a phone. Turns a raw clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/cinematic-phone`
- **comic-panel** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Comic Panel video-editing style for Claude: Comic-book edit: speech-bubble captions, halftone dots, POW/BAM stamps on punchlines. Use for comedy, storytelling, gaming, reactions, kids content. Turns a raw clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/comic-panel`
- **copy-video-style** [niche] (jasonc00person/claude-copy-style, MIT): Studies one reference video frame by frame, writes a one-page style card, and renders a 20 s original example in that style; never edits the user's own footage. _Needs: HyperFrames, ffmpeg, Node; fetches reference video links; free sample of a paid community product_  
  Path: `skills/jasonc00person-copy-style/copy-video-style`
- **countdown-list** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Countdown List video-editing style for Claude: Top-N countdown: a big rank number stamps in for each item with its name in a banner beside it. Use for top 5 / top 10 lists, rankings, tools, tips, product round-ups. Turns a raw clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/countdown-list`
- **data-story** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Data Story video-editing style for Claude: Analyst look: every number becomes an animated counter or bar chart beside the speaker on a dark grid. Use for finance, business, market updates, research results, any talk with numbers. Turns a raw clip into a finished 16:9 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/data-story`
- **depth-type** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Depth Type video-editing style for Claude: A giant one-word headline sits behind the speaker's head and changes with every sentence. Use for statements, opinions, motivational and personal-brand reels where one word sums up each sentence. Turns a raw clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/depth-type`
- **device-fly** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Device Fly video style for Claude: Your screen recording on a 3D phone (or laptop) that flies in over a moving gradient, with kinetic titles. Use for app and website promos, feature launches, product demos without a face on camera. Builds a finished 9:16 motion-graphics video (no camera footage needed) with the video-studio-core engine.  
  Path: `skills/viprasol-video-studio/device-fly`
- **doc-real** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Doc Real video-editing style for Claude: Documentary realism: letterboxed frame, film grade, small lowercase subtitles and a location tag. Use for mini-documentaries, founder stories, travel, interviews, brand films. Turns a raw clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/doc-real`
- **dual-subs** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Dual Subs video-editing style for Claude: Two-language captions: the original word-by-word on top, a translated line underneath, both readable. Use for reaching a second audience: Hindi + English, Spanish + English, any pair. Turns a raw clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/dual-subs`
- **editorial-cards** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Editorial Cards video-editing style for Claude: Editorial explainer on a warm paper page: your footage sits in a tilted rounded card that moves to a new spot every sentence, big black words land as you say them, and key words get hand-drawn circles and underlines. Use for explainers, essays, interviews, education, opinions and thought-leadership clips. Turns a raw talking clip into a finished 9:16 edit with the video  
  Path: `skills/viprasol-video-studio/editorial-cards`
- **essay-mode** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Essay Mode video-editing style for Claude: Video-essay explainer: paper textures, highlighter marks, serif headings, a chart or card every 8-10 s. Use for 16:9 explainers, analysis, history, news breakdowns, 'why X happened' videos. Turns a raw clip into a finished 16:9 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/essay-mode`
- **event-promo** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Event Promo video style for Claude: Announcement promo: event name in kinetic type, date and place chips, countdown-style energy, ticket CTA. Use for events, webinars, launches, sales, workshops, live streams. Builds a finished 9:16 motion-graphics video (no camera footage needed) with the video-studio-core engine.  
  Path: `skills/viprasol-video-studio/event-promo`
- **frame-studio** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Frame Studio video-editing style for Claude: Magazine layout: the speaker framed in a rounded panel on a cream page with an editorial headline and serif captions. Use for personal brands, coaches, interviews, thought leadership, LinkedIn video. Turns a raw clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/frame-studio`
- **glass-ribbon** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Glass Ribbon video-editing style for Claude: A glowing violet glass ribbon flows behind you (and across you) in a deep purple scene with soft light orbs; glass cards pop on key words and captions mix clean sans with italic serif. Use for tech, AI, product, coaching and premium short talking-head reels. Turns a raw talking clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion g  
  Path: `skills/viprasol-video-studio/glass-ribbon`
- **glow-cutout** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Glow Cutout video-editing style for Claude: You, cut out with a soft golden glow, over a blurred and darkened copy of your own shot, with a gold-accent title and boxed karaoke captions. Use for interviews, podcasts clips, opinions, explainers and premium talking-head reels. Turns a raw talking clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/glow-cutout`
- **grid-stage** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Grid Stage video-editing style for Claude: Dark studio stage: your background becomes a black grid with a soft spotlight and a slow-turning disc, one giant word sits behind your head each sentence, small uppercase captions and glass pills. Use for podcasts, interviews, founder and creator clips, business and tech talking heads. Turns a raw talking clip into a finished 9:16 edit with the video-studio-core engine (tran  
  Path: `skills/viprasol-video-studio/grid-stage`
- **halo-cut** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Halo Cut video-editing style for Claude: Clean premium reel: tight jump cuts, word-by-word captions, zoom punches on key words. Use for any talking-head clip for Reels, Shorts or TikTok: tips, opinions, stories, announcements. Turns a raw clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/halo-cut`
- **highlighter-study** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Highlighter Study video-editing style for Claude: Study-notes look: key words in the captions get a yellow highlighter swipe, notes cards pop up for definitions and lists. Use for students, exam prep, teachers, explainers, book summaries. Turns a raw clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/highlighter-study`
- **kinetic-launch** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Kinetic Launch video style for Claude: Type-only motion piece: bold words slam in one after another in sync with the beat or voiceover. Use for launch teasers, announcements, quotes, manifesto videos, intros, ads without footage. Builds a finished 9:16 motion-graphics video (no camera footage needed) with the video-studio-core engine.  
  Path: `skills/viprasol-video-studio/kinetic-launch`
- **logo-sting** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Logo Sting video style for Claude: A 3-6 second logo reveal with light rays, a ring burst and the brand name typing in underneath. Use for channel intros and outros, brand idents, video endings, app splash animations. Builds a finished 16:9 motion-graphics video (no camera footage needed) with the video-studio-core engine.  
  Path: `skills/viprasol-video-studio/logo-sting`
- **loop-ambient** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Loop Ambient video-editing style for Claude: Seamless looping visual: drifting gradient, morphing blob and moving bars behind a short quote or track title. Use for music posts, quotes, podcast audiograms, livestream backgrounds, website hero videos. Turns a raw clip into a finished 1:1 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/loop-ambient`
- **minimal-mono** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Minimal Mono video-editing style for Claude: Quiet and premium: small lowercase captions, slow push-in, faded film tone. Nothing else. Use for thoughtful talks, founders, design, philosophy, calm storytelling. Turns a raw clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/minimal-mono`
- **neon-marquee** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Neon Marquee video-editing style for Claude: Your real shot cut into wide and tight shots per phrase (close-ups, an extreme close-up on the payoff), a huge glowing electric-blue marquee scrolling sideways at the top, compact caption chips with the key word in a blue italic box, a lime label bar, heavy blur transitions and a dark moody grade. Use for podcast clips, interviews, tech, news and bold opinion reels. Turns   
  Path: `skills/viprasol-video-studio/neon-marquee`
- **neon-orbit** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Neon Orbit video-editing style for Claude: A glowing cyan ring and orbiting lights behind the speaker's head, neon captions, night-time grade. Use for tech, crypto, gaming, nightlife, AI and futuristic topics. Turns a raw clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/neon-orbit`
- **news-desk** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): News Desk video-editing style for Claude: Broadcast news look: breaking-news lower third, scrolling ticker, LIVE chip and boxed captions. Use for news updates, market news, announcements, reaction and commentary. Turns a raw clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/news-desk`
- **paper-cut** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Paper Cut video-editing style for Claude: Handmade scrapbook look: taped paper captions, tilted stickers on key words, marker arrows. Use for lifestyle, creators, education for young audiences, DIY, food, travel. Turns a raw clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/paper-cut`
- **pod-frame** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Pod Frame video-editing style for Claude: Podcast edit: auto camera switching by who is talking, name cards, quote pulls and a live audio bar. Use for video podcasts and interviews with 2-4 cameras (or one wide shot). Turns a raw clip into a finished 16:9 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/pod-frame`
- **poster-pop** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Poster Pop video-editing style for Claude: Retro collage edit: the background behind you swaps to a new bold poster pattern (stripes, checkerboard, grid, sunburst, colour field) on every sentence, with a chunky slab headline, full-screen pattern interstitials and warm film grain. Use for stories, opinions, fun explainers, music and nostalgic or playful personal-brand reels. Turns a raw talking clip into a finished 9:  
  Path: `skills/viprasol-video-studio/poster-pop`
- **product-spotlight** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Product Spotlight video style for Claude: Studio product shot: your product image floats on a spotlight, feature callouts draw in with arrows. Use for e-commerce, product launches, merch, physical products, catalogue reels. Builds a finished 9:16 motion-graphics video (no camera footage needed) with the video-studio-core engine.  
  Path: `skills/viprasol-video-studio/product-spotlight`
- **quote-card-reel** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Quote Card Reel video-editing style for Claude: Calm pull-quote reel: the speaker darkened behind, each sentence set as large serif typography. Use for podcast quotes, wisdom, motivational lines, LinkedIn and X clips. Turns a raw clip into a finished 4:5 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/quote-card-reel`
- **soft-gradient** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Soft Gradient video-editing style for Claude: Airy wellness look: speaker in a big rounded frame on a slowly moving pastel gradient, glassy word chips. Use for wellness, mindfulness, beauty, coaching, parenting, soft-sell brands. Turns a raw clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/soft-gradient`
- **split-proof** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Split Proof video-editing style for Claude: Speaker in the bottom half, proof in the top half: a new card, number, image or clip for every claim. Use for claims that need evidence: results, reviews, comparisons, news reactions, tutorials. Turns a raw clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/split-proof`
- **sticker-pop** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Sticker Pop video-editing style for Claude: Playful: key words stamp in as die-cut stickers around the speaker with emoji bursts and pops. Use for kids and family content, food, pets, lifestyle, fun education. Turns a raw clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/sticker-pop`
- **swiss-poster** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Swiss Poster video-editing style for Claude: International typographic style: huge left-aligned black/red type behind the speaker on a strict grid, red bar accent. Use for design, architecture, business, art and serious opinion pieces. Turns a raw clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/swiss-poster`
- **terminal-tech** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Terminal Tech video-editing style for Claude: Developer look: captions typed into a terminal window, code-comment key words, green-on-black. Use for coding, AI, automation, trading bots, dev tools, tech tutorials. Turns a raw clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/terminal-tech`
- **testimonial-card** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Testimonial Card video style for Claude: A real customer quote shown as a clean card: avatar, stars, the quote typing in word by word, name and role. Use for social proof posts, client reviews, case-study teasers (real reviews only). Builds a finished 4:5 motion-graphics video (no camera footage needed) with the video-studio-core engine.  
  Path: `skills/viprasol-video-studio/testimonial-card`
- **tutorial-steps** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Tutorial Steps video-editing style for Claude: Screen tutorial: your screen recording fills the frame, your face in a round bubble, numbered step banners. Use for software tutorials, how-tos, app walkthroughs, trading platform guides. Turns a raw clip into a finished 16:9 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/tutorial-steps`
- **vhs-tape** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): VHS Tape video-editing style for Claude: 1990s camcorder: REC dot and timecode, colour bleed, tape noise, chunky yellow subtitles. Use for nostalgia, storytelling, behind-the-scenes, music, comedy, throwback content. Turns a raw clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/vhs-tape`
- **whiteboard-host** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Whiteboard Host video-editing style for Claude: Teacher layout: speaker in a panel on the left, notes appear in marker handwriting on a paper board on the right. Use for lessons, courses, coaching, exam prep, science and maths explainers. Turns a raw clip into a finished 16:9 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/whiteboard-host`
- **y2k-chrome** [niche] (Viprasol-Tech/claude-video-editing-skills, MIT): Y2K Chrome video-editing style for Claude: Glossy Y2K: chrome bubble words behind the speaker, sparkles, pastel pill captions. Use for fashion, beauty, music, pop culture, Gen-Z lifestyle. Turns a raw clip into a finished 9:16 edit with the video-studio-core engine (transcribe, auto-cut, motion graphics, sound, grade).  
  Path: `skills/viprasol-video-studio/y2k-chrome`

## Added in round 2 (25 kept of 32, all MIT)

Reviewed by reading SKILL.md and grepping scripts (not run). 5 promoted to core. Dropped and removed: review-video (uploads renders to a paid service), motion-design and jianying-editor (personal/Windows workflows with unaudited scripts), wjs-dubbing-video and wjs-localizing-video (paid/personal TTS and publishing), and two kevinbadi split-animated skills (paid HeyGen/Apify, Instagram scraping). Removed from kept skills: WoopSocial posting files, Fish Audio TTS script. Caveats: wjs-burning-subtitles downloads an ffmpeg binary from evermeet.cx (use your own ffmpeg instead); several skills use npx, yt-dlp or optional cloud transcription (ask first); mohcen56 kit skills reference a tools/ folder that is not bundled.

- **wjs-editing-multicam** [niche] (jianshuo/claude-skills, MIT): Use when the user has 2+ recordings of the same event (each with a `.sync.json` sidecar from wjs-syncing-multicam) and wants them combined into a single MP4 — auto-switching between cams second-by-second on audio energy, with opti
  Path: `skills/jianshuo-video/wjs-editing-multicam`
- **wjs-syncing-multicam** [niche] (jianshuo/claude-skills, MIT): Use when the user has 2+ video / audio recordings of the same event captured by different devices (cameras, phones, separate audio recorders) and wants them aligned to a single common timeline. Outputs only a lightweight `.sync.js
  Path: `skills/jianshuo-video/wjs-syncing-multicam`
- **wjs-burning-subtitles** [useful] (jianshuo/claude-skills, MIT): Use when the user has a video + an SRT and wants the subtitles either burned into the pixels (libass, always-visible) or soft-muxed as a togglable track. Also handles the final composite step for the localization pipeline — burn s
  Path: `skills/jianshuo-video/wjs-burning-subtitles`
- **wjs-reframing-video** [useful] (jianshuo/claude-skills, MIT): Use when the user wants to convert a video between horizontal and vertical orientations while preserving the inverted aspect ratio (16:9 ↔ 9:16, 4:3 ↔ 3:4, 21:9 ↔ 9:21). The skill crops a narrow band from the source and tracks the
  Path: `skills/jianshuo-video/wjs-reframing-video`
- **wjs-segmenting-video** [niche] (jianshuo/claude-skills, MIT): Use when the user has a long-form video (interview / lecture / podcast / conversation) and a transcript SRT, and wants to extract 3–6 stand-alone topical short clips from it. This skill ONLY cuts and crops — it produces raw clips 
  Path: `skills/jianshuo-video/wjs-segmenting-video`
- **wjs-translating-subtitles** [niche] (jianshuo/claude-skills, MIT): Use when the user has an SRT (or transcript text) in one language and wants it translated to another, with punctuation-bounded re-segmentation so cues end at real sentence breaks. Simplified Chinese (zh-CN) and English (en) are fi
  Path: `skills/jianshuo-video/wjs-translating-subtitles`
- **wjs-transcribing-audio** [niche] (jianshuo/claude-skills, MIT): Use when the user has audio or video and wants a timestamped transcript (SRT) in the source language. Routes by source language — Chinese defaults to Volcano (豆包) ASR; other languages (Spanish, English, Portuguese, French, Italian
  Path: `skills/jianshuo-video/wjs-transcribing-audio`
- **wjs-overlaying-video** [niche] (jianshuo/claude-skills, MIT): Use when the user has one or more video clips and wants to add post-production on top — AI-generated cover as first frame, HTML/CSS captions synced to SRT, kinetic illustration overlays at hook moments, chapter chips, end-card CTA
  Path: `skills/jianshuo-video/wjs-overlaying-video`
- **editor** [core] (MakeMyClip/editor, MIT): Local, open-source video editor that agents drive with FFmpeg and whisper.cpp. Use when the user wants to edit a video file - cut out silence, pauses or dead air; remove repeated takes or cut words using the transcript; add captio
  Path: `skills/makemyclip-editor/editor`
- **recut** [core] (Romeoonchain/recut, MIT): Complete video editor, motion designer and sound designer with a memory. Learns any creator's style from their videos frame by frame and sound by sound, stores it, and edits the user's clips in it. Handles reels, ads, talking head
  Path: `skills/romeoonchain-recut/recut`
- **video-edit** [core] (YildizDikme/claude-video-edit, MIT): Edit talking-head, tutorial, explainer and Short videos with Claude Code. Word-accurate cuts from raw takes, motion graphics built as HTML + GSAP (optionally three.js) pages locked to the spoken words, sound effects synthesized in
  Path: `skills/yildizdikme-video-edit/video-edit`
- **reverse-engineer** [niche] (kevinbadi/open-edits, MIT): Reverse-engineer the editing style of any reference video (YouTube / Reels / TikTok URL or a local file) and turn it into the first iteration of a new editing skill. Measures pacing (cuts, shot lengths), motion, faces/layout, colo
  Path: `skills/kevinbadi-open-edits/reverse-engineer`
- **fireship-style-short** [niche] (kevinbadi/open-edits, MIT): Vertical (9:16, 1080x1920) short-form version of the Fireship "Code Report" editor for Shorts / Reels / TikTok, 30 to 60 s over a voiceover or any audio overlay. Faceless, 100% B-roll that LITERALLY shows each line (real news/even
  Path: `skills/kevinbadi-open-edits/fireship-style-short`
- **longform-animated-talking-head** [niche] (kevinbadi/open-edits, MIT): Edit a LANDSCAPE (16:9, YouTube long-form) talking-head clip Kevin records at his desk into a fast-paced animated hyper-edit — 1920x1080, split layout by default (animation slot left, his head in a ringed card right) with full-ble
  Path: `skills/kevinbadi-open-edits/longform-animated-talking-head`
- **fireship-style-edit** [niche] (kevinbadi/open-edits, MIT): Edit or build a FACELESS, Fireship "Code Report"-style tech news video (16:9, 1920x1080) — narrator never on screen, 100% B-roll that LITERALLY shows what each line says (footage of the actual person/event via fetch_footage.py, re
  Path: `skills/kevinbadi-open-edits/fireship-style-edit`
- **video-editing** [useful] (nopefallacy/vertical-video-editing-skills, MIT): Turn an approved script, provided talking-head/voiceover media, and gathered assets into a polished, creator-grade vertical (9:16) short rendered with HyperFrames. Encodes a non-negotiable init→preview→lint→render→verify workflow;
  Path: `skills/nopefallacy-vertical-video/video-editing`
- **video-editing-skill** [core] (social-media-skills/video-editing-skill, MIT): Video editing skill: edit a talking-head video (YouTube video, course lesson, product demo, podcast on camera, vlog) the way an editor would. Transcribes with word timestamps (free local faster-whisper, your own Groq or OpenAI key
  Path: `skills/socialmediaskills-video-editing/video-editing-skill`
- **edit** [niche] (Mohcen56/ytb-edit-kit, MIT): Edit a long YouTube video (or a reel) in code from the creator's voiceover - word screens, website and app screens with markers, b-roll, GIFs and memes, versus cards, bars, gauges, flows, node diagrams, maps, re-created chats and 
  Path: `skills/mohcen56-ytb-edit-kit/edit`
- **design-system** [useful] (Mohcen56/ytb-edit-kit, MIT): Grill the creator until they have their own visual system for videos and thumbnails - colors, fonts, text style, captions, sound rules, editing pace and things they never do - then write it to brand/design.md and brand/design.json
  Path: `skills/mohcen56-ytb-edit-kit/design-system`
- **script-and-audio** [useful] (Mohcen56/ytb-edit-kit, MIT): Write or tighten a YouTube script so it edits cleanly in code (short beats, clear turns, concrete examples, line-to-visual plan) and prepare/cut the voiceover audio (transcribe, catch Whisper skipped spans, tighten pauses, check W
  Path: `skills/mohcen56-ytb-edit-kit/script-and-audio`
- **transcribe** [useful] (DojoCodingLabs/remotion-superpowers, MIT): Transcribe audio or video files to text with timestamps. Produces word-level Caption JSON through the official remotion-captions flow (npx remotion whisper transcribe, or ElevenLabs Scribe via @remotion/elevenlabs when local trans
  Path: `skills/dojo-remotion-superpowers/transcribe`
- **add-captions** [useful] (DojoCodingLabs/remotion-superpowers, MIT): Add TikTok-style, karaoke, YouTube or minimal captions to your Remotion video. Gets word-level captions through the official remotion-captions flow (npx remotion whisper transcribe, or ElevenLabs Scribe via @remotion/elevenlabs wh
  Path: `skills/dojo-remotion-superpowers/add-captions`
- **add-transitions** [niche] (DojoCodingLabs/remotion-superpowers, MIT): Add professional scene transitions to your Remotion video. Choose from fade, slide, wipe, flip, clock-wipe and light-leak overlays — with spring or linear timing.
  Path: `skills/dojo-remotion-superpowers/add-transitions`
- **create-short** [useful] (DojoCodingLabs/remotion-superpowers, MIT): Create a short-form vertical video (TikTok, Instagram Reels, YouTube Shorts). Optimized 9:16 pipeline with a live Studio preview, auto-captions, hook-first structure, and background music mood selection; renders to MP4 only when y
  Path: `skills/dojo-remotion-superpowers/create-short`
- **edit** [core] (Jakeschincariol/master-skills, MIT): Edit talking-head and short-form video end to end: cut dead space, ums and retakes, add word-timed captions, dynamic visuals and stop motion, then finish the audio at -14 LUFS and export for Reels, TikTok and Shorts. Combines the 
  Path: `skills/jakeschincariol-master-skills/edit`

Also added as a slash command (not a skill): `commands/external/aroll-davinci.md` (DayadaUP/claude-code-auto-video-edit, MIT): Whisper transcript to DaVinci Resolve timeline plus SRT.

## Added in round 3 (16 skills, 7 repositories, all MIT)

Mostly unreviewed (tier `unrated`). Reviewed by reading: `cut` promoted to core (rigorous local take-picking, dropout repair, join checks); `clipper` and `color-grading` rated useful (clipper: its Drive/Google Doc upload scripts were removed; color-grading: a strict typed-JSON executor that needs the ffmpeg-skill engine in this pack). The WoopSocial posting files were removed. yt-dlp appears in several skills: use it only on your own or licensed videos. `color-grading` mentions `rm -rf /` only as a blocked command in its safety tests.

- **cut** [core] (Liamrjohnston/ai-video-editor, MIT): Cut raw talking-head footage into a tight spoken edit. Finds the best complete take of every line, removes every bit of dead air down to the frame, never clips the end of a word or chops a breath in half, and checks every join for
  Path: `skills/liamrjohnston-ai-video-editor/cut`
- **captions** [unrated] (Liamrjohnston/ai-video-editor, MIT): Make the captions for a talking-head Reel: two or three words a screen and never more than three visible, built from the cut's word timings, placed where they read best in each layout (just above the head, in the split-screen seam
  Path: `skills/liamrjohnston-ai-video-editor/captions`
- **hook-opening** [unrated] (Liamrjohnston/ai-video-editor, MIT): Design the first 3 seconds of a talking-head Reel: the topic is clear in the first 1 to 2 seconds with the sound off, and big on-screen text (3 to 5 words, at most 2 lines, inside the safe zone, one or two words in an accent colou
  Path: `skills/liamrjohnston-ai-video-editor/hook-opening`
- **music** [unrated] (Liamrjohnston/ai-video-editor, MIT): Put one music bed under the voice of a talking-head Reel: starts after the hook, fades in and out, trimmed or looped to the video length, ducked under speech so the voice always stays on top, then levelled to about -14 LUFS with a
  Path: `skills/liamrjohnston-ai-video-editor/music`
- **sound-effects** [unrated] (Liamrjohnston/ai-video-editor, MIT): Put a sound effect on every movement in a Reel, at the exact frame it moves, chosen from a curated 45-sound bank (plus any of your own) for what actually fits. One riser after the hook, exact hit counts, no repeats on neighbouring
  Path: `skills/liamrjohnston-ai-video-editor/sound-effects`
- **cover** [unrated] (Liamrjohnston/ai-video-editor, MIT): Make the Reel cover from the Reel itself: find the frame in the first 3 seconds where the big hook text is fully on screen, use that exact frame as the cover, and check the text sits inside the area that survives Instagram's 3:4 p
  Path: `skills/liamrjohnston-ai-video-editor/cover`
- **style** [unrated] (Liamrjohnston/ai-video-editor, MIT): Keep a talking-head Reel's layout the same every time, in the style the user picked (Clean and simple, Split screen, or Full cinematic with motion graphics). Codes every line into layout modes (IN BIG, IN SMALL, OUT, FULL), places
  Path: `skills/liamrjohnston-ai-video-editor/style`
- **clipper** [useful] (RealAdii/clipper-skill, MIT): Turn a long podcast, interview, panel, livestream or X broadcast into a pack of topical, post-ready short clips, like an AI clipping SaaS but running on your own machine (macOS, Windows or Linux) with no per-minute fees. Downloads
  Path: `skills/realadii-clipper/clipper`
- **edit-footage** [unrated] (TheNoumanDev/zero-dollar-studio, MIT): Turn your own raw talking-head recording (phone or webcam, several takes, flubs, "um"s and pauses) into a finished vertical reel for $0, locally. Local tools transcribe it word by word, keep the best take of every line, cut false 
  Path: `skills/zero-dollar-studio/edit-footage`
- **snipshorts** [unrated] (TheNoumanDev/zero-dollar-studio, MIT): Turn a long podcast, interview, talk, Twitch/YouTube stream or gameplay video (GTA 6, GTA V RP, Fortnite) (YouTube link or local video) into vertical Shorts/Reels/TikToks for $0, as a free, open-source OpusClip alternative with no
  Path: `skills/zero-dollar-studio/snipshorts`
- **make-video** [unrated] (TheNoumanDev/zero-dollar-studio, MIT): Make a finished social video (YouTube Short, Instagram Reel or YouTube long-form) for $0 with Remotion and local AI tools, from a one-line idea to a checked MP4. It covers script writing, voices (Chatterbox, with optional cloning 
  Path: `skills/zero-dollar-studio/make-video`
- **podcast-summary** [unrated] (TheNoumanDev/zero-dollar-studio, MIT): Turn a podcast or interview link into an animated summary video for $0, locally. Whole-sentence clips of the speakers' real voices are cut from the episode (word-snapped, silence-walked, Whisper-checked), and on screen each speake
  Path: `skills/zero-dollar-studio/podcast-summary`
- **color-grading** [useful] (kajisho5/color-grading-skill, MIT): Deterministic colour grading / colour correction execution Skill for the AI Video Production Ecosystem. Use it when a caller (normally video-production-agent) has already decided which colour treatment to apply to a video and need
  Path: `skills/kajisho5-color-grading/color-grading`
- **auto-captions-skill** [unrated] (social-media-skills/auto-captions-skill, MIT): Auto captions for videos, made on the user's own computer by their AI agent: transcribes speech with a time for every word (free local Whisper by default, or the user's own Groq or Deepgram key, or existing subtitles), proofreads 
  Path: `skills/socialmediaskills-auto-captions/auto-captions-skill`
- **awa-video-reel** [unrated] (Awa67572/awa-video-reel, MIT): Edit any video up to 1 minute so the visuals and sound match what is being said. It transcribes the video, plans an edit from the words (48 face-tracked effects, captions and text cards built in HyperFrames, camera punch-ins, opti
  Path: `skills/awa-video-reel/awa-video-reel`
- **youtube** [unrated] (AgriciDaniel/claude-youtube, MIT): The ultimate YouTube creator skill. Covers channel audits, video SEO, retention-engineered scripts, hook writing, thumbnail briefs, content strategy, content calendars, Shorts optimisation, analytics interpretation, monetisation p
  Path: `skills/agricidaniel-claude-youtube/youtube`

## Not bundled (licence), still worth knowing

- **appariciojunior/video-editor-skills** (CC BY-NC 4.0 (non-commercial)). 12 DaVinci Resolve skills for a first-pass vlog edit: transcript rough cut, pacing rules, B-roll, voice/loudness, captions, music ducking, Remotion motion overlays, YouTube export. Not bundled: commercial use not allowed (you run an agency). Link: https://github.com/appariciojunior/video-editor-skills
- **mrpaidsocial/mrpaidsocial-video-editor-agent** (No license file (all rights reserved by default)). 21 short-form skills: style-clone a reference reel, branded motion-graphics edits, ElevenLabs sound design, frame-level QA, hook variations, B-roll capture, timeline-comment review loop, CapCut export. Not bundled: no permission to redistribute. Link: https://github.com/mrpaidsocial/mrpaidsocial-video-editor-agent
- **Clipwing/skills** (No license file). real-sfx (sound design from your own sound libraries) and hyperframes-to-after-effects (convert HyperFrames projects into editable After Effects projects). Not bundled: no permission to redistribute. Link: https://github.com/Clipwing/skills
- **mattypark/Motion-graphics-skill** (No license file). One large skill (motion-video-director) to plan, animate, caption and sound-design edited videos and talking-head edits rendered locally. Not bundled: no permission to redistribute. Link: https://github.com/mattypark/Motion-graphics-skill
- **Vibha-Ramprakash/claude-video-effects** (PolyForm Noncommercial 1.0.0). 56 talking-head video effects (face tracking, behind-your-head layers). Not bundled: commercial use not allowed. Link: https://github.com/Vibha-Ramprakash/claude-video-effects
- **YeJe-cpu/SeeCut** (PolyForm Noncommercial 1.0.0). An editor that watches its own cut: talking-head or AI-avatar video to a finished, effect-styled short (Chinese-focused). Not bundled: commercial use not allowed. Link: https://github.com/YeJe-cpu/SeeCut
- **naomimetzger/cookbook** (Custom: free to use for your own videos, may not be redistributed). 10 tasteful talking-head edit recipes that render a still first and only render the video after you approve. Not bundled: redistribution not allowed. Use it from the original repo. Link: https://github.com/naomimetzger/cookbook
- **remotion-dev/skills** (No license file in the skills repo. Remotion itself: free for individuals and organisations up to 3 people, otherwise a paid Company License). Remotion's own official skills (best practices, rendering, captions, audio, 3D, charts, license help). Not bundled (no redistribution licence). Because you run an agency, check Remotion licensing before using Remotion for client work; HyperFrames (Apache-2.0) is an alternative. Link: https://github.com/remotion-dev/skills
- **JimLiu/baocut** (BaoCut Community License (source-available)). AI video agent with an editable timeline: transcribe, subtitle, translate, dub, cut and animate (27 skills). Not bundled: custom licence restricting redistribution of its code. Link: https://github.com/JimLiu/baocut
- **0xsline/OpenChatCut** (AGPL-3.0). Local-first conversational video editor with a multi-track timeline and agent skills. Not bundled: copyleft licence; use from the original repo. Link: https://github.com/0xsline/OpenChatCut
- **pireel/pireel** (AGPL-3.0). Open-source AI video editor (captions, cuts, B-roll, export to Premiere and DaVinci) driven over MCP. Not bundled: copyleft licence. Link: https://github.com/pireel/pireel
- **openclaw-easy/ViralMint** (AGPL-3.0). Local video pipeline: scout trending videos, download, edit and publish. Not bundled: copyleft licence. Link: https://github.com/openclaw-easy/ViralMint
- **Fangx-AI/fangxin-cut-skill** (AGPL-3.0 (code) and CC BY-SA 4.0 (docs)). Talking-head and screen-demo cutting: split recordings, choose takes, compare covers. Not bundled: copyleft / share-alike terms. Link: https://github.com/Fangx-AI/fangxin-cut-skill
- **jtydhr88/screenwriting-skills** (MIT). 27 professional screenwriting and dramaturgy skills. Not bundled: out of scope (screenwriting, not editing). Useful if you want scripting skills. Link: https://github.com/jtydhr88/screenwriting-skills
- **kangarooking/director-skills** (MIT). Prompt-writing skills for AI video generation (action, emotion, cinematic asset prompts). Removed from the bundle: generation-prompt skills for AI video models, not footage editing. Link: https://github.com/kangarooking/director-skills
- **alisadiq-ai/favstash-ai-video-editing-skills (two skills removed)** (Apache-2.0). Cloud posting, scheduling and idea-finding skills. publish-and-analyze and find-ideas removed: they depend on a paid cloud service and publish-and-analyze advises altering reposts to dodge platform duplicate detection. The other FavStash skills stay in the bundle. Link: https://github.com/alisadiq-ai/favstash-ai-video-editing-skills
- **weiyu-vibevideo-skills (sakuraoxo-clio)** (CC BY-NC-SA 4.0). Behind-the-person big type and circle-window relationship graphs. Not bundled: non-commercial. Link: https://github.com/sakuraoxo-clio/weiyu-vibevideo-skills
- **palmier-io/palmier-pro** (GPL-3.0). macOS video editor built for AI. Not bundled: copyleft. Link: https://github.com/palmier-io/palmier-pro
- **hoodini/yuv-studio, AISEO-VirtualabDigital/mcp-video-editor** (AGPL-3.0). Open-source editors an agent can drive. Not bundled: copyleft. 
- **ChatCut-Inc/agent-plugin, video-db/skills** (Apache-2.0 / MIT). Depend on a hosted editing service, so footage would leave the machine. Not bundled.
- **vargHQ/skills, Vincentwei1021/anything2explainer, doorlessai/explainer-video and similar** : AI generation or animation, not footage editing, and generation costs credits. Not bundled.
- **zhuyansen/awesome-claude-video-skills, subclip-app/community-video-editing-skills** : link directories; worth browsing for more.
- **oil-oil/oil-studio-skill, blotato/contentskills, TubeLabHQ/youtube-research-skills, EditAtlas/skills** (MIT / Apache-2.0). Need a vendor app or hosted service, or are research rather than editing. Not bundled.
