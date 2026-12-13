---
name: interview
description: "Phase 1c. Interview the user about the open decisions from IDEA.md and blindspots.md, and record every answer in a file. Use before writing SPEC.md."
---

Recommended: Opus, medium effort.

1. Read IDEA.md, `docs/design/blindspots.md` and anything in `docs/design/`.
2. Interview the user with the AskUserQuestion tool. Rules:
   - Ask about decisions and taste, not things you can find out yourself by reading or testing.
   - At most 4 questions per round, concrete options, your recommendation first and marked.
   - Continue until the architecture-changing items are all answered. Usually 2–5 rounds.
   - If an answer opens a new question, ask it in the next round.
3. After each round, append the questions and answers to `docs/design/interview.md`
   (date, question, chosen option, any notes the user typed). Never keep answers only in chat.
4. End with a short summary of the decisions and anything still open.
5. Next step: `/playbook:spec`.
