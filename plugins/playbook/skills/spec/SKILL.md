---
name: spec
description: "Phase 2. Write or update SPEC.md from IDEA.md, the blind-spot pass, prototypes and the interview. Use when the user is ready to turn decisions into a spec."
---

Recommended: Opus, high effort.

1. Read IDEA.md, `docs/design/blindspots.md`, `docs/design/interview.md` and `docs/design/`.
2. Write SPEC.md with these sections:
   - Goal: one paragraph.
   - Users and context.
   - Requirements: Must / Should / Won't (this version).
   - Acceptance criteria: numbered `AC-1`, `AC-2`… Each one is testable by a program or by
     a short, specific manual check. One behaviour per criterion.
   - Constraints: platforms, performance budgets, dependencies allowed.
   - Decisions: short list; each important one becomes a decision record later (Phase 4).
   - Open questions: anything still unknown, with who answers it and by when.
3. Every requirement traces to something the user said. Mark anything you inferred with
   "(inferred: confirm)" and ask about those before finishing.
4. Prefer "Won't" over silently leaving things out.
5. Next step: `/playbook:stress-test` in a **fresh session** (`/clear` first), so the reviewer
   hasn't seen how the spec was written.
