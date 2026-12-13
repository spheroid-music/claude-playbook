---
name: blindspots
description: "Phase 1a. Find what the user hasn't thought about yet: hidden decisions, risks and unknowns in IDEA.md. Use after IDEA.md is filled in."
---

Recommended: Opus, high effort. Missing a blind spot here costs the most later.

1. Read IDEA.md (and SPEC.md if it exists).
2. List what the user hasn't decided but will have to. Look at: data (what is stored, where,
   for how long, what happens on loss), platforms and devices, offline and failure behaviour,
   performance and latency budgets, security and secrets, accessibility, cost, maintenance,
   distribution and updates, and "what happens when it's used in a way nobody planned".
3. For each item: one line on why it matters for *this* project, and whether it's a decision
   (the user picks), a risk (we test it early), or an unknown (a prototype answers it).
4. Mark the 3–7 that would change the architecture if answered differently.
5. Suggest small prototypes for unknowns that are cheaper to try than to argue about.
   Prototypes go in `docs/design/` and are kept.
6. Write the result to `docs/design/blindspots.md` (overwrite on re-run; it's a working file).
7. Tell the user the next step: build any prototypes they want, then `/playbook:interview`.

Do not write the spec yet. Do not propose solutions in detail; name the question.
