---
name: idea
description: "Phase 0. Help turn a rough idea into IDEA.md, the worksheet every later phase reads. Use when starting a new project or when the user describes an idea they want to build."
argument-hint: "[rough idea]"
---

Recommended: Sonnet, medium effort. This is conversation, not deep reasoning.

The user's idea: $ARGUMENTS

1. If `IDEA.md` doesn't exist, copy the worksheet layout from the template's IDEA.md
   (sections: In one sentence, The problem, A good day with it, Must/nice/not doing,
   Constraints, Taste, Open questions).
2. Fill what you can from what the user already said. Leave `{{FILL: ...}}` for the rest.
3. Ask about the remaining gaps with the AskUserQuestion tool: at most 4 questions per round,
   concrete options, most important first. Two rounds at most. This is a sketch, not the spec.
4. Write the answers into IDEA.md in the user's words. Don't add features they didn't ask for;
   put your own suggestions under "Open questions" marked as suggestions.
5. Finish by telling the user the next step: `/playbook:blindspots`.
