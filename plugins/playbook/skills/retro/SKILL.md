---
name: retro
description: "Short retrospective after a milestone: what slowed us down, and which fixes to the loop (tests, checks, scripts, AGENTS.md rules) would prevent it. Use after shipping a milestone."
argument-hint: "[milestone]"
---

Recommended: Sonnet, medium effort.

1. Read the milestone's progress files, `.review/` round files, and git log for the milestone.
2. Find the friction: repeated mistakes, review findings that recurred, commands typed by hand
   more than once, questions the agent had to ask, places the spec was unclear.
3. For each, propose the smallest durable fix and say where it goes:
   a test, a check in `scripts/check`, a script in `scripts/`, a line in AGENTS.md,
   a doc in `docs/`, or a spec clarification (through a decision record).
4. Ask the user which to apply (AskUserQuestion, multi-select). Apply the chosen ones.
5. Append a short "Retro" section to the milestone's last progress file.
