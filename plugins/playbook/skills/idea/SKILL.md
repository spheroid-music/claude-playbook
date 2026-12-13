---
name: idea
description: "Phase 0. Help turn a rough idea into IDEA.md, the worksheet every later phase reads. Use when starting a new project or when the user describes an idea they want to build."
argument-hint: "[rough idea]"
---

Recommended: Sonnet, medium effort. This is conversation, not deep reasoning.

The user's idea: $ARGUMENTS

1. Use the worksheet in `IDEA.md` (from the project template). Its sections: the idea in one
   sentence, why I want it, who I am here, who uses it and when, what done looks like,
   must / nice / not doing, constraints, taste and references, open questions and risks.
2. Fill what you can from what the user already said. Write `?` where the user doesn't know yet.
3. Ask about the remaining gaps with the AskUserQuestion tool: at most 4 questions per round,
   concrete options, most important first. Two rounds at most. This is a sketch, not the spec.
4. Write the answers into IDEA.md in the user's words. Don't add features they didn't ask for;
   put your own suggestions under "Open questions" marked as suggestions.
5. Finish by telling the user the next step: `/playbook:blindspots`.
