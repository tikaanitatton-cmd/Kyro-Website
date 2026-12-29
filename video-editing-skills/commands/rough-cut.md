---
description: Transcript-driven rough cut as an edit decision list
argument-hint: [transcript path] [plan.md]
---
Ground rules: work on copies, never overwrite originals. Write outputs to ./edit-out/ and version them (v1, v2). Ask before sending any media off this machine and never upload or publish without the human saying so. Use the installed skills named below if present; otherwise follow the steps here.

Task: rough-cut for: $ARGUMENTS

From the transcript and plan, build edit-out/edl.json: ordered clips with source file, in, out, reason. Snap every cut to silence (pad 150-300 ms around speech). Keep the last fluent take. Render a half-size draft by concatenating with 10-30 ms audio fades at each cut. Report total length vs target and the five biggest cuts so the human can veto them.

Related skills: aroll-draft, editor-handoff.
