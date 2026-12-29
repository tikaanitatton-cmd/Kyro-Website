---
description: Remove dead air with safe thresholds
argument-hint: [file] [aggressiveness: light|normal|tight]
---
Ground rules: work on copies, never overwrite originals. Write outputs to ./edit-out/ and version them (v1, v2). Ask before sending any media off this machine and never upload or publish without the human saying so. Use the installed skills named below if present; otherwise follow the steps here.

Task: cut-silence for: $ARGUMENTS

Detect silence (silencedetect noise -35 dB). Collapse pauses over ~0.5 s to ~0.25 s; keep 150-300 ms room around speech; keep deliberate pauses before punchlines (600-900 ms); podcasts and interviews tolerate up to ~0.9 s. Apply 10-30 ms equal-power fades at every join. Output a cut list and a draft so the human can hear it before committing.

Related skills: cut-silences, dead-air-cleanup.
