# Video Editing Skills Pack (long-form and short-form)

What is in this folder:

| File / folder | What it is |
|---|---|
| `skills/` | 437 agent skills (SKILL.md plus their text references) from 54 open-source GitHub repositories, MIT or Apache-2.0 licensed. One folder per source repo, one sub-folder per skill, LICENSE kept in each. |
| `QUICK-REFERENCE.md` | Two-page cheat sheet of the rules the sources agree on. Best single file to give another agent. |
| `MASTER-PLAYBOOK.md` | Full distilled playbook in four parts (long-form, short-form, technical craft, motion graphics) with `[source/skill]` tags and the places where sources disagree. |
| `SKILL-CATALOG.md` / `catalog.json` | Every skill: what it does, category, tier (core / useful / niche / unrated), tools needed, path, licence. Also lists repos that were NOT bundled and why. |
| `SAFETY-NOTES.md` | Review findings: telemetry, paid or cloud services, installers, licence cautions. |
| `commands/` | 58 Claude Code slash commands in 11 groups (`/probe`, `/cut-silence`, `/captions`, `/hook-lab`, `/export`, `/qa` ...). Index in `commands/COMMANDS.md`. Install: `cp commands/*.md ~/.claude/commands/` |
| `Video-Editing-Skills-Guide.pdf` | All of the above in one PDF for pasting or uploading into another agent. |

## How to plug it into another agent
1. **Agents with a skills folder (Claude Code, Codex, Cursor, Gemini CLI):** copy the skill folders you want from `skills/<repo>/<skill>/` into the agent's skills directory (for Claude Code: `~/.claude/skills/` or `<project>/.claude/skills/`). Start with the `core` tier in the catalog. Do not install all 437 at once: many overlap and each adds to the agent's context.
2. **Agents without skills support:** upload `Video-Editing-Skills-Guide.pdf` or paste `QUICK-REFERENCE.md` plus the Part you need from `MASTER-PLAYBOOK.md`.
3. **Always tell the agent:** read skill files as reference, ask before sending any media off the machine, never upload or publish without approval.

## Tools the skills assume (install only what you use)
ffmpeg and ffprobe, a local speech-to-text (whisper / faster-whisper), Node.js, and for motion graphics either HyperFrames (Apache-2.0) or Remotion (free for up to 3 people, otherwise a paid company licence). DaVinci Resolve Studio for the Resolve skills. Several skills offer paid optional services (ElevenLabs, Gemini, Kie.ai); they are opt-in.

## Licence and attribution
Each bundled skill belongs to its author; the original LICENSE file sits in each source folder. Repository links are in SKILL-CATALOG.md. This pack's own text (QUICK-REFERENCE, MASTER-PLAYBOOK, catalog) is a paraphrased summary of those sources.
