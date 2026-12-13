---
name: agent-audit
description: "Audit the project's agent setup: AGENTS.md length and truth, settings, hooks, sandbox, skills, plugin version, and stale instructions. Use every few months or when Claude keeps making the same mistake."
---

Recommended: Sonnet, medium effort.

Check each item and report pass / fix with the specific line:

1. AGENTS.md is under 80 lines, every command in it runs, every path exists, and nothing in it
   duplicates what a linter or `scripts/check` already enforces. Mark lines that don't change
   behaviour as candidates for deletion; shorter instructions get followed better.
2. CLAUDE.md is exactly `@AGENTS.md`.
3. `.claude/settings.json` parses; the sandbox is enabled with `allowUnsandboxedCommands: false`;
   the deny list covers .env and secrets; the hooks point at scripts that exist.
4. `.claude/settings.build.json` denies editing SPEC.md.
5. `/doctor` reports no problems (ask the user to run it and paste the result if you can't).
6. The playbook plugin is enabled. Suggest `/plugin marketplace update claude-playbook` to get
   the latest skills.
7. Scripts in `scripts/` all have a `Usage:` line and are referenced from `docs/reference/`.
8. playbook.json commands match the real test commands.
9. Recurring review findings in `.review/` that no check prevents yet.

Offer to apply the fixes; apply only the ones the user approves.
