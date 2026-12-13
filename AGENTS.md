# AGENTS.md

This repo is a Claude Code plugin marketplace with one plugin, `playbook`
(plugins/playbook). The spec is docs/SPEC.md; the matching project template is
spheroid-music/claude-project-template.

## Commands

- `scripts/check`: validates frontmatter, read-only agents and JSON; also runs
  `claude plugin validate` when claude is installed. Must pass before every commit.

## Where things live

| What | Where |
| --- | --- |
| Skills (one per playbook step) | plugins/playbook/skills/<name>/SKILL.md |
| Reviewer agents | plugins/playbook/agents/<name>.md |
| Plugin manifest and version | plugins/playbook/.claude-plugin/plugin.json |
| Marketplace manifest | .claude-plugin/marketplace.json |
| Spec and decisions | docs/SPEC.md |

## Rules

- Each SKILL.md stays under 150 lines and writes its output to files, never only to chat.
- Reviewer agents keep `tools: Read, Grep, Glob` and a `model:` line.
- Skills with side effects outside the repo (push, merge, tag, launch) set
  `disable-model-invocation: true`.
- Paths and script names used by skills must exist in claude-project-template. Change both
  repos together.
- Bump `version` in plugin.json (SemVer) and add a CHANGELOG entry for every release;
  installed copies update only when the version changes.
- Keep the skill table in README.md in sync (both copies).
