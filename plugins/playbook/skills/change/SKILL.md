---
name: change
description: "The change loop for a bug fix or small feature after v1: reproduce or specify, test first, fix, check, update docs and CHANGELOG. Use for any bug report or small change request."
argument-hint: "<bug or change description>"
---

Recommended: Sonnet, medium effort. Opus for bugs you can't reproduce.

The request: $ARGUMENTS

1. **Size it.** If it changes what the product promises (new AC, changed behaviour users rely
   on, new dependency), stop and suggest `/playbook:scope` instead.
2. **Branch:** `fix/<slug>` or `feat/<slug>`.
3. **Bug:** reproduce it with a failing test first. If you can't reproduce it, say so and list
   what you tried. Don't fix what you can't see.
   **Small feature:** add an `AC-n` to SPEC.md only if the user approves (it's a promise), add the
   feature to features.json, write its test first.
4. Fix until the test passes, running only the tests for what you changed. Then `scripts/check`
   must pass before you commit.
5. Add a line under Unreleased in CHANGELOG.md (Fixed / Added / Changed).
6. Update docs the change touches. If the bug revealed a missing check, add it.
7. `/playbook:review` with the reviewers the change needs (often just spec and docs-drift),
   then `/playbook:ship`.
