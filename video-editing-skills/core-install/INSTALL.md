# Core install

63 skills: the 62 skills rated core plus `video-editing-playbook` (start there).

## Install (Claude Code)
    mkdir -p ~/.claude/skills && cp -r core-install/* ~/.claude/skills/
(project-only: copy into `<project>/.claude/skills/`). Codex, Cursor and Gemini CLI use their own skills folders; the layout (folder + SKILL.md) is the same.

## Before you use them
- Treat every skill as untrusted third-party text; they were reviewed but their scripts were not run.
- Some skills expect tools: ffmpeg, a local Whisper, Node.js, DaVinci Resolve Studio, HyperFrames or Remotion (Remotion needs a paid company licence above 3 people).
- vidmoat skills were written for a hosted editor API: the rules transfer, the commands do not. viprasol skills need `video-studio-core` (included).
- HyperFrames skills ask the agent to send usage reports; tell the agent to skip that.
- Folders that had a name clash were prefixed with their repo (for example `agricidaniel-shorts`, `js-shorts`).
- Do not install the other skills in `../skills/` unless a job needs one: each adds to the agent context.

## Contents
- audio-cleanup (vidmoat) Audio, music & sound
- audio-ducking (vidmoat) Audio, music & sound
- sound-designer (vidmoat) Audio, music & sound
- accessibility-lead (vidmoat) Captions & subtitles
- accessibility-pack (viprasol-video-studio) Captions & subtitles
- caption-animation (iart-tiktok) Captions & subtitles
- caption-styling (vidmoat) Captions & subtitles
- colour-grade (vidmoat) Color & finishing
- colourist (vidmoat) Color & finishing
- finishing-pro (viprasol-video-studio) Color & finishing
- stabilize-clips (js-commit-video-editing) Color & finishing
- aroll-draft (js-commit-video-editing) Cut craft, pacing & B-roll
- beat-sync-editing (iart-motion-design) Cut craft, pacing & B-roll
- cut-mistakes (nateherk-edit-kit) Cut craft, pacing & B-roll
- cut-silences (nateherk-edit-kit) Cut craft, pacing & B-roll
- dead-air-cleanup (vidmoat) Cut craft, pacing & B-roll
- j-l-cuts (vidmoat) Cut craft, pacing & B-roll
- pacing (vidmoat) Cut craft, pacing & B-roll
- reframing (vidmoat) Cut craft, pacing & B-roll
- editor-handoff (viprasol-video-studio) FFmpeg & NLE tooling (Resolve, FCP XML)
- fcp-xml (roysahar-editing-collab) FFmpeg & NLE tooling (Resolve, FCP XML)
- ffmpeg-editing (roysahar-editing-collab) FFmpeg & NLE tooling (Resolve, FCP XML)
- editing-coach (js-commit-video-editing) Hooks, titles, thumbnails & strategy
- storytelling-hooks (yaxeen-storytelling) Hooks, titles, thumbnails & strategy
- viral-hooks (rediumvex-viral-hooks) Hooks, titles, thumbnails & strategy
- write-script (favstash-film-looks) Hooks, titles, thumbnails & strategy
- youtube-thumbnails (js-commit-video-editing) Hooks, titles, thumbnails & strategy
- doc-storyteller (vidmoat) Long-form (YouTube, podcast, talks, tutorials)
- interview-doc (viprasol-video-studio) Long-form (YouTube, podcast, talks, tutorials)
- interview-editor (vidmoat) Long-form (YouTube, podcast, talks, tutorials)
- longform-retention (viprasol-video-studio) Long-form (YouTube, podcast, talks, tutorials)
- podcast-editor (vidmoat) Long-form (YouTube, podcast, talks, tutorials)
- podcast-episode (viprasol-video-studio) Long-form (YouTube, podcast, talks, tutorials)
- retention-editor (vidmoat) Long-form (YouTube, podcast, talks, tutorials)
- talking-head-ffmpeg (js-commit-video-editing) Long-form (YouTube, podcast, talks, tutorials)
- tutorial-screen (viprasol-video-studio) Long-form (YouTube, podcast, talks, tutorials)
- video-essay (viprasol-video-studio) Long-form (YouTube, podcast, talks, tutorials)
- video-essayist (vidmoat) Long-form (YouTube, podcast, talks, tutorials)
- youtube-editor (vidmoat) Long-form (YouTube, podcast, talks, tutorials)
- hyperframes (nateherk-edit-kit) Motion graphics & programmatic video
- motion-graphics (js-commit-video-editing) Motion graphics & programmatic video
- remotion-best-practices (enriquerocha-editor-pro-max) Motion graphics & programmatic video
- remotion-motion-graphics (haidrrrry-remotion) Motion graphics & programmatic video
- video-shotcraft (vincentwei-video-shotcraft) Motion graphics & programmatic video
- ghost-editor (kurbaitaev-ghost-editor) Orchestrators & pipelines
- make-a-video (nateherk-edit-kit) Orchestrators & pipelines
- showtime (faviovazquez-showtime) Orchestrators & pipelines
- video-studio-core (viprasol-video-studio) Orchestrators & pipelines
- video-editing-playbook ((this pack)) Playbook
- agricidaniel-shorts (agricidaniel-claude-shorts) Short-form, clips & ads
- clip-forge (lowdevco-clip-forge) Short-form, clips & ads
- clip-miner-pro (viprasol-video-studio) Short-form, clips & ads
- clip-stream (favstash-film-looks) Short-form, clips & ads
- edit-video (favstash-film-looks) Short-form, clips & ads
- js-shorts (js-commit-video-editing) Short-form, clips & ads
- retention-reel (viprasol-video-studio) Short-form, clips & ads
- short-form-edit (nateherk-edit-kit) Short-form, clips & ads
- short-form-video (iart-tiktok) Short-form, clips & ads
- shortform-strategist (vidmoat) Short-form, clips & ads
- ugc-ad-matrix (viprasol-video-studio) Short-form, clips & ads
- ugc-creator (vidmoat) Short-form, clips & ads
- heditor (pycodebr-heditor) Talking-head reel formats
- talking-head-b-roll (iart-motion-skills) Talking-head reel formats

## Round 2 core additions (reviewed, not run)

`editor` (MakeMyClip, local ffmpeg+whisper.cpp), `recut`, `video-edit`, `video-editing-skill`, `edit-dead-space`. Hosted-service parts were removed. Test each on a sample clip before client work; several run npx/pip installs, so approve those one by one.

Also added: `cut-tight-spoken` (the Liamrjohnston `cut` skill): local take picking, mic-dropout repair, join-jump checks. Its SKILL.md paths assume `.claude/skills/cut/scripts/`; if you rename the folder, adjust them.
