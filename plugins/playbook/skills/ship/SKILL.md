---
name: ship
description: "Ship the current branch through a pull request: check, push, open the PR, wait for CI, merge only when green and the user agrees. Use when a milestone or change is ready to land on main."
disable-model-invocation: true
---

Recommended: Sonnet, low effort.

!`git status --short --branch`

1. Refuse if on `main`. Refuse if there are uncommitted changes (offer to commit them first).
2. Run `scripts/check`. If it fails, stop and show why.
3. Make sure the review happened: look for `.review/<label>/round-*.md`. If none, ask the user
   whether to run `/playbook:review` first.
4. `git push -u origin HEAD`.
5. Open the PR if none exists: `gh pr create --fill`, then edit the body to follow
   `.github/pull_request_template.md` (what and why, linked features, checklist ticked honestly).
6. Wait for CI: `gh pr checks --watch`. If it fails, show the failing step and stop.
7. Ask the user to confirm the merge. Then `gh pr merge --squash --delete-branch`.
8. `git switch main && git pull`. Update STATE.md if the phase changed.

Never merge with failing CI. Never force-push. Never push directly to main.
