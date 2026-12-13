---
name: git-rescue
description: "Diagnose and fix a git mess safely: read-only diagnosis first, a safety branch, then the smallest fix, asking before anything destructive. Use when git is in a confusing or broken state."
argument-hint: "[what happened]"
---

Recommended: Sonnet, medium effort.

What the user says happened: $ARGUMENTS

1. **Diagnose read-only.** Run `git status`, `git log --oneline --graph -15 --all`,
   `git reflog -15`, `git stash list`, `git worktree list`. Don't change anything yet.
2. **Explain** in plain words what state the repo is in and how it probably got there.
   The user is new to git: one sentence on the concept involved.
3. **Safety branch** before any change: `git branch rescue-$(date +%s)`.
4. **Propose the smallest fix**, using `docs/how-to/git-rescue.md` where it applies. Say what
   each command will do. Prefer `git revert` over rewriting pushed history, `git restore` over
   `git checkout --`, `reset --keep` over `reset --hard`.
5. Ask before running anything that discards work (reset, clean, checkout of files, force push,
   branch -D). Then run it and show `git status` after.
6. If the situation isn't in `docs/how-to/git-rescue.md`, add a row for it.
