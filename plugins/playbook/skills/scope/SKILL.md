---
name: scope
description: "Expand scope safely: run a delta blind-spot pass and interview for the new feature set, update SPEC.md through a decision record, and plan migrations first. Use when adding a significant new capability after v1."
argument-hint: "<new capability>"
---

Recommended: Opus, high effort.

The new capability: $ARGUMENTS

1. **Orient** (`/playbook:orient` if this is a cold start).
2. **Delta blind spots.** Same as `/playbook:blindspots`, but only for what the new
   capability changes or breaks: data shape, existing ACs, performance budgets, docs.
   Write `docs/design/<slug>-blindspots.md`.
3. **Delta interview.** AskUserQuestion for the decisions it raises. Record answers in
   `docs/design/<slug>-interview.md`.
4. **Decision record.** `scripts/new-adr "Add <capability>"` describing the scope change and
   any records it supersedes. The user accepts it before SPEC.md changes.
5. **Spec update.** New ACs get new numbers (never reuse or renumber). Changed ACs: mark the
   old text in the record, update in place.
6. **Plan with migrations first.** If stored data or config changes shape, the first milestone
   is the migration with a test on a copy of real data. Then the feature milestones.
7. Decide the version bump (SemVer): new backwards-compatible capability is minor; breaking
   is major. For a major version, archive the old spec in `docs/history/SPEC-v<N>.md`.
8. Update features.json and PLAN.md, run `scripts/check`, and hand off.
