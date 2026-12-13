---
name: handoff
description: "End-of-session handoff: rewrite STATE.md, write today's progress file, commit and push, so the next session (or person) can start cold. Use at the end of every working session."
argument-hint: "[slug]"
---

Recommended: Sonnet, low effort.

!`git status --short --branch`

1. Write `progress/<YYYY-MM-DD>-<slug>.md` (slug = $ARGUMENTS or the branch name). If the file
   exists, append a new section. Contents: what was done, decisions made (link records),
   what's half-done and exactly where, what failed and what was tried, and questions for the user.
2. **Rewrite** STATE.md (not append). At most 60 lines: phase, milestone, what works, what's
   broken or risky, the single next step, and what's waiting on the user.
3. Check the leave-behinds: docs touched, CHANGELOG Unreleased, scripts for repeated
   commands, decision records, design assets saved.
4. Run `scripts/check`. Commit everything with `Handoff: <slug>`.
5. Push the branch (`git push -u origin HEAD`). If there's no remote, warn the user that the
   work exists only on this computer.
6. Tell the user in 3–5 lines where things stand and what the next session starts with.
