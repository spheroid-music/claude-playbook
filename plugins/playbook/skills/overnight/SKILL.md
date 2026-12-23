---
name: overnight
description: "Prepare a guarded unattended run: check it's a good fit, write the goal file, and give the exact command to launch scripts/overnight. Use when the user wants Claude to work overnight or while away."
argument-hint: "[what to work on]"
disable-model-invocation: true
---

Recommended: Opus, medium effort. Judging readiness is the important part.

1. Check the five conditions and report each as yes or no with evidence:
   1. The work is written down (milestone in PLAN.md, features with ACs).
   2. `scripts/check` really tests it (run it; look at what the tests cover).
   3. It doesn't need the user's taste or decisions mid-way.
   4. Everything is committed and pushed.
   5. The user has done a supervised run of similar work recently (ask if unsure).
   If any is "no", say what to do first and stop.
2. Write `.claude/state/overnight-goal.md`: the goal (from $ARGUMENTS or the next milestone),
   the feature ids in scope, what "done" means, what to do when blocked (write it down, move
   on, never edit SPEC.md), that nobody will answer questions, that other agents' objections are
   judged by their evidence, and that it must end by writing `progress/{date}-overnight.md`
   and updating STATE.md.
3. Tell the user to run, in their own terminal (not inside Claude):
   ```
   scripts/overnight --goal-file .claude/state/overnight-goal.md --dry-run
   scripts/overnight --goal-file .claude/state/overnight-goal.md
   ```
   Mention the caps ($5, 60 turns by default; `--budget`, `--turns` to change them) and that
   the report lands in `.claude/state/overnight/`.
4. Remind them of the morning routine: read the report, `/playbook:review` in the worktree,
   then `/playbook:ship` or throw the worktree away.
