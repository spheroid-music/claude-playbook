---
name: health
description: "Periodic health check: dependencies, CI, docs drift, backlog, STATE.md freshness, and a quick security pass. Use monthly, or before returning to a project after a break."
---

Recommended: Sonnet, medium effort.

Write `progress/<YYYY-MM-DD>-health.md` with a section per item:

1. **Checks.** `scripts/check`. Also the CI status of main: `gh run list --branch main --limit 5`.
2. **Dependencies.** Open Dependabot/Renovate PRs (`gh pr list --author app/dependabot`): which
   are safe to merge (CI green, patch or minor), which need attention. Anything deprecated
   or unmaintained in the project's direct dependencies.
3. **Docs drift.** Run `playbook:review-docs-drift` over the whole repo.
4. **Memory.** Is STATE.md current? Are there proposed decision records older than a month?
5. **Backlog.** Anything in BACKLOG.md that's now cheap, obsolete, or a duplicate.
6. **Security.** Secrets in history (same grep as `/playbook:v1-audit`), and any security
   advisories GitHub reports (`gh api repos/{owner}/{repo}/dependabot/alerts` if available).
7. Summary: top 3 actions, each small enough for one `/playbook:change`.
