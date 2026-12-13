---
name: stress-test
description: "Phase 3. Attack SPEC.md with fresh eyes before any code exists: ambiguity, contradictions, untestable criteria, missing failure cases. Use after writing the spec, ideally in a fresh session."
---

Recommended: Opus, high effort. Run after `/clear` so you haven't seen the spec being written.

1. Launch the `playbook:review-spec` agent on SPEC.md. In parallel, launch `playbook:review-adversary`
   with the instruction: "Find the cheapest way this project fails or gets abandoned."
2. Check each finding yourself against SPEC.md. Drop any that don't hold up.
3. Write the surviving findings to `docs/design/stress-test.md`: severity, the section, the
   problem, a suggested fix, and the question for the user if it needs a decision.
4. If a finding needs a quick experiment (a performance or library question), propose a spike:
   a throwaway script that becomes `scripts/bench-<name>` if it's worth keeping.
5. Ask the user about the decision-needing findings (AskUserQuestion), then update SPEC.md.
6. Next step: `/playbook:scaffold`.
