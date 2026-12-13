---
name: orient
description: "Cold-start orientation on a project: read the memory files and code layout, run the checks, and report where things stand before doing any work. Use at the start of a session after a long break, or on an unfamiliar project."
---

Recommended: Sonnet, medium effort.

!`git status --short --branch`
!`git log --oneline -10`

1. Read AGENTS.md, STATE.md, the newest two progress files, SPEC.md (skim), PLAN.md, and
   `docs/decisions/README.md`.
2. Run `scripts/check` and note failures.
3. Look at the code layout at the top level and one level down. Don't read every file.
4. Report in under 20 lines: what the project is, where it stands, what's broken or stale
   (STATE.md older than the last commits, failing features, proposed records waiting), and the
   recommended next step.
5. If the memory files disagree with the code, say so specifically. Don't fix anything yet.
