---
name: milestone
description: "The build loop for one milestone: plan, build feature by feature with tests, check, review, document, hand off. Use when starting or continuing a milestone."
argument-hint: "[milestone number]"
---

Recommended: Opus, medium effort. Sonnet is enough for a small, well-specified milestone.

Current git state:
!`git status --short --branch`

Milestone: $ARGUMENTS (if empty, use the lowest milestone with failing features).

1. **Orient.** Read STATE.md, the newest progress file, PLAN.md for this milestone, and its
   entries in features.json. Run `scripts/check`; if it fails for reasons outside this
   milestone, fix that first.
2. **Branch.** Work on `m<N>-<slug>`, never on main.
3. **Plan.** Write a short plan of the features in order. If anything in the spec is unclear,
   ask the user now rather than guessing.
4. **Build, one feature at a time.** For each feature:
   - Write or extend a test for its acceptance criterion first, and watch it fail.
   - Implement until that test passes, running only the tests for what you changed. Then run
     `scripts/check` once before committing; if it fails, fix it and run it again.
   - Set `passes: true` and list the test in `tests`. Change nothing else in features.json.
   - Commit: `F-<n>: <what it does>`.
5. **Verify like a user.** Run the thing. For anything visual, save a screenshot to
   `docs/design/`. Note anything that only a human can judge.
6. **Review.** Run `/playbook:review M<N>`.
7. **Leave things better.** Docs touched, CHANGELOG under Unreleased, scripts for anything
   you repeated, decision records for questionable choices.
8. **Hand off.** Run `/playbook:handoff`, then tell the user what to try by hand and suggest
   `/playbook:ship`.

Never edit SPEC.md during this loop. If the spec is wrong, stop and tell the user, or write
a proposed decision record and continue with other features.
