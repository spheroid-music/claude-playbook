---
name: spec
description: "Phase 2. Write or update SPEC.md from IDEA.md, the blind-spot pass, prototypes and the interview. Use when the user is ready to turn decisions into a spec."
---

Recommended: Opus, high effort.

1. Read IDEA.md, `docs/design/blindspots.md`, `docs/design/interview.md` and `docs/design/`.
2. Write SPEC.md with these sections: Goal (one paragraph), Users and context, Core flows,
   Requirements (Must / Should / Won't this version), Acceptance criteria, Architecture (high
   level: components, data model, key interfaces, stack and why), Quality bars (numbers),
   Guardrails, Decisions (one-line reason each; Phase 4 turns them into records),
   Assumptions, Open questions, References.
   - Each acceptance criterion on its own line as `- AC-n: ...`, checkable by a program or a
     short manual check, one behaviour each. `scripts/check` reads these IDs.
   - No step-by-step implementation; the builder chooses the path.
3. Every requirement traces to something the user said. Mark anything you inferred with
   "(inferred: confirm)" and ask about those before finishing.
4. Prefer "Won't" over silently leaving things out.
5. Next step: `/playbook:stress-test` in a **fresh session** (`/clear` first), so the reviewer
   hasn't seen how the spec was written.
