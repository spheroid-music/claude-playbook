---
name: refactor
description: "Refactor or migrate safely: define the judge (tests that prove behaviour is unchanged) first, then change in small verified steps. Use for restructuring code, swapping a library, or migrating data."
argument-hint: "<what to refactor or migrate>"
---

Recommended: Opus high to plan; Sonnet medium to execute the steps.

Target: $ARGUMENTS

1. **Judge first.** Before touching code, decide how we'll know nothing broke: the existing
   tests, plus characterization tests for current behaviour that isn't covered. For data
   migrations: a test that runs the migration on a copy of real data and compares results.
   Write those tests, run them, and commit them on their own.
2. **Decision record** if the change is one someone could question (new library, new layout).
3. **Plan small steps**, each leaving `scripts/check` green. Write the plan into the record or
   PLAN.md.
4. **Execute** step by step, committing after each. If a step turns red and the fix isn't
   obvious, revert that step (`git revert` or `git restore`) rather than piling on.
5. For mechanical changes across many files, consider `/batch` or parallel worktrees, but only
   after the judge exists.
6. Update docs and AGENTS.md (paths, commands), CHANGELOG (Changed), then review and ship.
