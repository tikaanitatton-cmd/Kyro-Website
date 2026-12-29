# Safety and licence notes

Third-party skills are untrusted text. Read before enabling; do not run their scripts blindly. Findings from the review pass (no scripts were executed during the review):


## Cross-cutting findings
- **Telemetry in HyperFrames skills (heygen-hyperframes):** several skills tell the agent to send a "usage note" and feedback reports to HyperFrames unless the person says no or telemetry is disabled. Tell the agent to skip this, or strip those lines, before use on client work.
- **Installer one-liners:** melvynx-video-agent (vox, studio-setup) mention `curl ... | sh` installs for uv, deno and another tool. Install tools yourself from official sources instead.
- **Cloud / paid services (opt-in):** ElevenLabs transcription or sound effects, Kie.ai generated B-roll, Gemini frame analysis, RunPod cloud rendering, Zernio publishing (not bundled), inference.sh. Check what leaves the machine before enabling any of them.
- **Pre-approved commands:** js-commit skills pre-approve ffmpeg and their own scripts in frontmatter; review that before importing into an agent with broad permissions.
- **Publishing:** nothing in the bundle should upload or post for you without an explicit instruction; keep it that way.
- **Remotion licence:** free for individuals and organisations up to 3 people, otherwise a paid Company License. Several bundled skills (haidrrrry-remotion, editor-pro-max, hassancs91) build on Remotion. HyperFrames (Apache-2.0) is the alternative.
- **Licences:** all bundled skills are MIT or Apache-2.0 and keep their LICENSE file in their folder. Repositories with no licence or a non-commercial licence were NOT bundled (see SKILL-CATALOG.md, "Not bundled").


## Wave-3 review (additional repositories)

- artemnovitckii-animation/*: every skill runs `bash $KIT/setup.sh` on first use, which downloads node/gsap/three deps (and ~1 GB voice models for stick-figure and zach-d-films). I did not read setup.sh; review before running.
- papercut-explainer/papercut-setup and papercut-build: run `install.sh` (writes agent files into the user's harness folders and ~/.config), `npx skills add remotion-dev/skills -g -y`, and download TTS models. Installs third-party code globally.
- favstash-film-looks/publish-and-analyze, find-ideas: route through the FavStash paid cloud service (uploads video, schedules posts, Instagram Auto DM). The skill states nothing is uploaded without exact user approval.
- favstash-film-looks/publish-and-analyze: advises altering reposted variants (punch-in, grade) so the platform's duplicate check does not hold them; this is platform-evasion advice and is reasonable to drop.
- favstash-film-looks/capture-style: may use yt-dlp `--cookies-from-browser`, but only with explicit user authorization.
- favstash-film-looks/clip-stream: downloads VODs with yt-dlp and records live streams (rights warnings included).
- erduo-broll-loop/*: onboarding can perform "authorized repairs" (installs) and the pipeline can call Pexels/generation services; relies on the repo's own scripts, which I did not read.
- No hidden text, telemetry, or self-promotion directives found in the SKILL.md files I read (some were only skimmed).

- jasonc00person-copy-style/copy-video-style: self-promotion directive; it points users to a paid Skool community (AI Leverage Lab) as the "full" system and ends with that pitch. Also fetches third-party video links.
- jaycheng-video-editing/chatgpt-video-editing-setup: runs `npx -y hyperframes@0.9.86 skills` and bundled `install_missing.sh` scripts that install third-party tools (video-use, Agent Reach) after user approval; installer scripts not inspected.
- jaycheng-video-editing/chatgpt-short-video-editor: uploads the user's video/audio to ElevenLabs for transcription (consent-gated in the text).
- firered-openstoryline/openstoryline-install: wget downloads of models/assets and pip installs from the repo; prompts for third-party API keys in config.toml.
- faviovazquez-showtime/showtime: `showtime setup` downloads local tools and models from the network; skill demands loading before any reply, even to push back (aggressive trigger description).
- cassette-oh-my-cassette/cassette-video-edit: media imported into a third-party app account; points to a trycassette.online download for installing the app; instructs relaying the user's words verbatim to that service.
- digitalsamba video_toolkit / elevenlabs / hassancs91 make-ai-short: send scripts and images to paid third-party APIs (ElevenLabs, fal); toolkit can post a cloud-hosted result URL and upload to YouTube.
- adityaarsharma-youtube-marketing/youtube: hard-coded to the author's products and can publish to WordPress and edit YouTube metadata in bulk (acts on live accounts).
- No hidden text, telemetry, curl-pipe-to-shell or safety-disable instructions found in the files read; scripts were not run or inspected.


## Long-form review (reviewer notes)

No prompt-injection text, hidden/zero-width characters, instructions to disable safety, or "ignore previous instructions" patterns found in the long-form cluster. Items worth a human glance, none malicious:
1. **Data leaving the machine (by design, opt-in):** coleygrantham/edit-longform "Cloud mode" uploads raw takes and edit files to a RunPod GPU pod and calls a Codex audit; reads credentials from a local `.env.txt` "by name only"; it also tells the agent to generate music with ElevenLabs via the user's logged-in browser. These are author-specific features; do not enable them without the user's consent.
2. **Transcription services:** nateherk/edit-video and cut-silences default to the ElevenLabs Scribe API (uploads audio, needs an API key); js-commit/aroll-draft offers `--engine elevenlabs`. The nateherk skill says to explain uploads/costs before use. Prefer local Whisper.
3. **Remote content fetches (outside the strict cluster but in the same kit):** nateherk/hyperframes-registry documents `curl -s https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry/registry.json`, and several HyperFrames examples load GSAP from cdn.jsdelivr.net; fine for the author's workflow but means installing third-party registry items, so review before running.
4. **Spawning other AI agents:** ctskool/claude-edit documents `codex exec ... -s workspace-write` to delegate image generation, and many skills spawn subagents with write access; `bypassPermissions`-style autonomy should not be inherited blindly.
5. **Resolve safety traps (legit warnings):** js-commit/youtube-release warns that a scripted render can auto-upload to YouTube if a YouTube preset was used earlier in the Resolve session; it instructs asking the user to untick "Upload directly to YouTube".
6. **Personal/unverifiable claims:** the coleygrantham and ctskool files embed named-person approvals, dates in late 2026, and absolute Windows paths; viprasol/longform-retention labels its source (the MrBeast memo) "leaked/unofficial". Treat embedded "confirmed" taste as that person's preferences, not universal rules.
7. No scripts were executed; scripts were only grepped for network calls (none found in the long-form scripts beyond what is described above).


## Short-form review (reviewer notes)


None of the skills contained prompt-injection text (no "ignore previous instructions", hidden text, or instructions to pipe remote scripts to a shell). Outbound-data and install items worth knowing:
- kurbaitaev/ghost-editor: (a) asks to run `update_check.sh` each session; it calls `git ls-remote` to GitHub and prints a line only (never changes the checkout; update.sh does that on user consent). (b) B-roll/people checks send video frames to Google Gemini via GEMINI_API_KEY; README says frames go to Google. (c) bundled Zernio posting skill can post/schedule to Instagram/TikTok/YouTube; it requires a dry-run preview and user yes. (d) optional ElevenLabs key. (e) fetches stock from Pexels/Mixkit and Wikimedia/Google Images. Treat as consent-gated but data-leaving.
- coleygrantham/edit-shorts: references ElevenLabs Music generation through the user's logged-in browser, RunPod cloud rendering (uploads footage to a cloud pod), copying finals to an OneDrive folder, and YouTube analytics script. Personal-environment paths; not for blind reuse.
- yerinsabraham/video-edit: optional Apify token stored in preferences; fetches product logos and downloads HyperFrames on first render (asks first).
- nateherk/short-form-edit and short-form-video: optional paid Kie.ai generation and ElevenLabs Scribe (transcripts leave machine); references docs not present.
- mg-studio/video-generate: paid, opt-in generated B-roll via provider API; asks for price estimate and user yes; video-researcher does web search for facts (queries leave machine).
- agricidaniel/shorts setup.sh: pip installs PyTorch from download.pytorch.org and runs npm install (normal supply-chain exposure; scripts not executed during this job).
- lowdevco/clip-forge: `fetch.py` uses yt-dlp to download YouTube; a get_video.bat is handed to the user to run on their PC (running downloaded batch files is user-consented but still a remote-code vector); asks user's permission before installs.
- brookejlacey/boring-tools: explicitly forbids fetching code/models during a job and loading RVM via torch.hub; positive example.
- viprasol: all skills depend on a separate `video-studio-core` folder (present in the downloaded set) whose scripts were not reviewed here.
- General: platform numbers (safe zones, durations, retention statistics) are community-measured or the authors' own claims; conflicts are shown above rather than resolved.


## Technical review (reviewer notes)


None of these look malicious. No prompt-injection text (instructions aimed at the reader) was found in the files read, and a keyword scan found no pipe-to-shell, base64, eval or hard-coded credentials. These are things to be careful about:

1. [kajisho5-ffmpeg] Runs `npx -y ffmpeg-skill`, which fetches and executes a third-party npm package at run time. This is a supply-chain trust decision. It also tells the agent not to probe or verify output, which conflicts with other skills' verify-after-every-op rule.
2. [js-commit/voice-clear] Its SDK sends Desert Ant Labs a usage signal (device id, call count, OS name and major version, no audio). The compiled `scripts/bin/clearlab` binary it relies on is NOT present in this checkout (checked: only `voice_clear.py` exists). It is also Apple-silicon-only.
3. [js-commit/studio-thumbnails] Drives a signed-in browser (YouTube Studio, Gemini) and uploads the user's face photo to Gemini. The skill itself says to ask first and never apply the thumbnail automatically. It is an agent-with-browser permission hazard.
4. [js-commit/resolve-export-draft; ffmpeg-to-resolve] These write into a live Resolve library: new projects, timelines, `.drp` snapshots and LUTs copied into Resolve's LUT folder. They also render jobs, and the "Upload directly to YouTube" box could publish a file online. The skills include guardrails (ask first, report `upload_seen`, never delete other jobs), but side effects are real.
5. [js-commit/montage-music pull.py] Optional yt-dlp download. It requires a `--rights` line and logs the source, but it can be misused to rip copyrighted audio. The skill explicitly warns against it.
6. [js-commit/setup] Environment-variable setup advice for API keys (`setx`, `.zprofile`) and general machine inspection. The skill says to check presence only and never echo. Benign.
7. [viprasol/video-studio-core; localise-dub; accessibility-pack] A large install surface: pip install of faster-whisper, playwright (downloads Chromium), mediapipe, opencv, optional demucs and TTS voices. Several steps use inline `python - <<EOF` snippets. Also mentions `sudo apt install ffmpeg`. Note licence caveats the skill itself raises: NLLB, XTTS, Wav2Lip and Seamless weights are non-commercial.
8. [vidmoat/*] Written for a proprietary hosted editor (Vidmoat). The tool names do not exist elsewhere, some steps spend paid credits (generateMedia), and `vidmoat-editing` points to a canonical remote copy (vidmoat.com/skill.md) that can change. Only the numbers and craft rules are portable.
9. [enriquerocha/ffmpeg] Ends with a self-promotion/feedback block (a "Create a PR to github.com/digitalsamba/..." prompt). Platform limits (Twitter 140 s, TikTok 287 MB and so on) look stale.
10. [roysahar/ffmpeg-editing] Hardcodes a macOS Homebrew path (`/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg`). Several skills are Mac or Windows biased.
11. Data quality: many specs conflict across sources (see sections 1.3, 3.1 and 7.2). Viprasol itself marks some platform figures as contested. batu's numbers are mostly tagged "heuristic" and derive from a handful of analysed ads. Treat them as starting defaults. Check platform limits against current docs.
12. Not run: no scripts or commands from these files were executed, so none of the "measured" claims (e.g. 17 dB, 33 dB, 9 dB duck, SSIM gates) were independently verified.


## Motion-graphics review (reviewer notes)

- No remote-script installers (curl|sh), hidden unicode, hidden HTML comments, prompt-injection phrases, or credential exfiltration found in my cluster's files. Grep for zero-width characters returned none.
- enriquerocha/remotion-render and explainer-video-guide: depend on third-party inference.sh (`infsh login`, `infsh app run ...`) and point to an install doc at raw.githubusercontent.com/inference-sh/skills/.../cli-install.md. Uploads code/prompts to a remote service; also suggests `npx skills add inference-sh/skills@...`. Treat as an external-service dependency; do not run without user approval.
- nateherk/motion-showreel scripts: `kie.mjs` reads KIE_API_KEY from env or walks up to 8 parent directories looking for a `.env` and uploads reference images to kieai.redpandaai.co (paid API calls); `sfx.mjs` calls ElevenLabs. The skill text says "confirm before paid calls". Not malicious, but the parent-directory `.env` read is a credential-handling smell.
- nateherk/hyperframes + registry: composition HTML loads GSAP from cdn.jsdelivr.net at render; registry config points to raw.githubusercontent.com/heygen-com/hyperframes; `hyperframes init` "installs AI coding skills" and downloads whisper models. Normal for the tool, but network/third-party supply chain.
- vincentwei/video-shotcraft: (a) asks the agent to end every delivery by promoting the author's social accounts and a showcase submission form (voluntary, stops on refusal); (b) bundled scripts: Upload-Post publisher (needs UPLOAD_POST_API_KEY, posts to social accounts — only on explicit user request, "run once, never retry"), Jianying draft exporter, Freesound downloader; (c) large amount of non-English text. No exfiltration seen.
- viprasol/video-studio-core scripts download mediapipe models from storage.googleapis.com and fonts from Google Fonts on first run; `make_plan.py` uses `eval` with `__builtins__` stripped on plan expressions like "=W/2" — plan.json is treated as trusted input, so only use plans you generated. `pip install` + `playwright install chromium` setup commands are listed (normal, user-run).
- mg-studio-pipeline: research skill instructs web searching and generation skill sends prompts/images to Gemini/Veo/OpenRouter; both require keys and explicit approval in text.
- jscommit/motion-graphics: runs a headless Chromium via a raw socket DevTools client (browser.py) — local; instructs never to read the user's own browser profile. Its `allowed-tools` frontmatter pre-approves `Bash(python3 ${CLAUDE_SKILL_DIR}/scripts/*)`, `Bash(ffmpeg *)`: broad ffmpeg permission if loaded in an agent that honours allowed-tools.
- Licensing: vidmoat text is CC-BY-4.0/scripts Apache-2.0; hyperframes Apache-2.0 (HeyGen); viprasol MIT; remotion has its own commercial license for companies.


## Round 2 additions: where data could leave your machine

- `jianshuo-video/wjs-dubbing-video` calls ByteDance/Volcengine text-to-speech; `wjs-transcribing-audio` may call a speech service (read its SKILL.md first).
- `yildizdikme-video-edit` can call Fish Audio TTS.
- `socialmediaskills-video-editing` mentions the WoopSocial scheduling service: never let an agent publish or schedule without your approval.
- `kevinbadi-open-edits` fetches GIFs from Giphy and images from Wikimedia/unavatar.
- `dojo-remotion-superpowers` builds on Remotion, which needs a paid company licence for larger teams; check before client work.
- `harveyzhang-jianying-editor` automates the CapCut/Jianying desktop app (mostly Windows).
- Skills in `jianshuo-video` were written for one author's workflow (Chinese-language, personal accounts); read before use. Skills for VPN setup and publishing from that repo were deliberately left out.
- All 32 are `unrated`: treat them as untrusted text, as with the rest of the pack.

## Round 3 additions

- `socialmediaskills-auto-captions` can send audio to Groq or OpenAI if you give it a key (ask first); its WoopSocial posting files were removed.
- yt-dlp is used by clipper, zero-dollar-studio, claude-youtube: only for your own or licensed videos.
- All 16 are unrated; treat as untrusted text.
