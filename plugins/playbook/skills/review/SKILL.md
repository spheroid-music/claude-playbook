---
name: review
description: "Run the read-only review panel on a milestone or branch: write the diff to a file, pick reviewers by risk, verify findings, fix blocking ones, at most 3 rounds. Use after building a milestone or before shipping."
argument-hint: "[label, e.g. M2]"
---

Recommended: you (the orchestrator) on Sonnet, medium effort. Reviewers set their own models.

1. **Scope.** Label = $ARGUMENTS, or the current branch name. Base = `main`.
   ```
   mkdir -p .review/<label>
   git diff main...HEAD > .review/<label>/diff.patch
   git diff --stat main...HEAD > .review/<label>/stat.txt
   ```
2. **Pick the panel** by what the diff touches. Always: `playbook:review-spec` and
   `playbook:review-docs-drift`. Add `playbook:review-data-integrity` if it stores, migrates or
   deletes data; `playbook:review-failure-modes` for I/O, networking, concurrency or error
   handling; `playbook:review-experience` for anything a user sees or hears;
   `playbook:review-adversary` for large or risky changes.
3. **Launch them in parallel** with the Agent tool. Give each the paths:
   `.review/<label>/diff.patch`, SPEC.md, AGENTS.md, the milestone in PLAN.md.
   Don't summarise the diff for them.
4. **Verify.** For each finding, open the cited file and line. Keep it only if it holds;
   a reviewer's confidence or severity label isn't evidence.
   Merge duplicates. Write `.review/<label>/round-<k>.md` with: reviewer, severity
   (blocking / should-fix / nit), cite, claim, verdict (kept / dropped: why).
5. **Fix** the blocking findings, then should-fix ones that are cheap. Run `scripts/check`.
6. **Next round** only with the reviewers that raised blocking findings, on a fresh diff.
   **Stop after 3 rounds.** If blocking findings remain, stop and ask the user. Don't loop.
7. **Fix the loop.** If a kind of finding came up twice, propose a test, a check in
   `scripts/check`, or a rule in AGENTS.md so it can't recur. Ask before adding it.
8. Summarise for the user: rounds, what was fixed, what was dropped and why, what's left.
