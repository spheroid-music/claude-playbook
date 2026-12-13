---
name: replan
description: "Re-plan the remaining milestones when reality has diverged from PLAN.md: something was harder, a prototype changed the picture, or priorities moved. Use when the plan no longer matches the work."
---

Recommended: Opus, high effort.

1. Read SPEC.md, PLAN.md, features.json, STATE.md and recent progress files.
2. Say plainly what changed and why the current plan no longer fits.
3. Propose a revised plan for the remaining milestones only. Done milestones stay as they are.
4. If the change touches the spec (scope, acceptance criteria), that's a decision: write a
   proposed decision record with `scripts/new-adr` and ask the user before editing SPEC.md.
5. After the user agrees: update PLAN.md, features.json (new or re-assigned milestones),
   SPEC.md if approved, and the record's status. Run `scripts/check`.
