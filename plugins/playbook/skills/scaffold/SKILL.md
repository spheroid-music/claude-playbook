---
name: scaffold
description: "Phase 4. Turn the approved SPEC.md into PLAN.md, features.json, decision records and a filled-in AGENTS.md, so building can start. Use when the spec is approved."
---

Recommended: Opus, high effort for the plan; the file edits are mechanical.

1. Read SPEC.md and `docs/design/`.
2. **Milestones** in PLAN.md: 3–8 milestones, each a thin end-to-end slice the user can try.
   The riskiest unknowns go first. For each: goal, features, how the user will check it,
   and the reviewers it needs.
3. **features.json**: one entry per acceptance criterion (or per part of one), shaped like
   `{"id": "F-1", "milestone": 1, "ac": ["AC-1"], "title": "...", "passes": false, "tests": []}`.
   Every `AC-n` in SPEC.md must be covered (`scripts/check` enforces this).
4. **Decision records**: for each entry in the spec's Decisions list, run
   `scripts/new-adr "<decision>"`, fill it in, and set `status: accepted` once the user agrees.
   Replace the spec's Decisions list with a link to `docs/decisions/`.
5. **AGENTS.md**: fill every `{{FILL}}`: what the project is, the stack, the real run, build
   and test commands. Keep it under 80 lines; detail goes to `docs/`.
6. **playbook.json**: put the real test and lint commands in `commands.check` (keep the
   template's own tests) and quick ones in `commands.fast`. Update CI, dependabot and
   .gitignore for the stack (see `docs/how-to/setup.md`).
7. Run `scripts/check`. It must pass (features failing is fine; the check is consistency).
8. Update STATE.md and commit on a branch: `git switch -c scaffold`.
9. Next step: `/playbook:milestone 1`.
