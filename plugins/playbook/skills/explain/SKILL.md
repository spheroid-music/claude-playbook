---
name: explain
description: "Explain a part of the project (code, a decision, a concept) at the user's level, optionally with a short quiz, and save the explanation to docs/explanation/. Use when the user wants to understand how something works."
argument-hint: "<topic or path>"
---

Recommended: Sonnet, medium effort. Opus for deep architecture questions.

Topic: $ARGUMENTS

1. Read the relevant code, decision records and docs first. If the topic is a milestone or
   branch (e.g. `M3`), explain the change instead: read `git diff main...HEAD`, the progress
   logs and any `.review/` round files, and include every judgment call the builder made.
2. Explain at the level of a smart beginner: start from what it does for the user, then how
   it works, then why it's built this way (link the decision record). Use one concrete example
   from this project. Name the general concept and its standard term so the user can look it up.
3. Include a small diagram (Mermaid) if the topic has flow or structure.
4. Ask if the user wants a quick quiz (3–5 questions) to check understanding. If yes, ask them
   one at a time and explain any wrong answer.
5. Offer to save the explanation as `docs/explanation/<slug>.md` so it's there for later.
