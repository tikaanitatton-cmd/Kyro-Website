---
description: Voice clean-up chain (high-pass, denoise, dereverb)
argument-hint: [file] [strength: light|normal]
---
Ground rules: work on copies, never overwrite originals. Write outputs to ./edit-out/ and version them (v1, v2). Ask before sending any media off this machine and never upload or publish without the human saying so. Use the installed skills named below if present; otherwise follow the steps here.

Task: audio-clean for: $ARGUMENTS

Start gentle: highpass=f=80, afftdn=nf=-25 (light denoise), optional deesser and dereverb. Render a before/after 20 s sample first and compare; stop when artefacts appear (watery or robotic voice). Never over-clean. Keep the original.

Related skills: audio-cleanup.
