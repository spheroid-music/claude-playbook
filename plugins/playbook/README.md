# claude-playbook

The Claude project playbook as Claude Code slash commands. Each step of the guide
(spec-first kickoff, milestone loop, review panel, maintenance) is a `/playbook:<step>`
skill, and the reviewers are read-only subagents.

It pairs with [claude-project-template](https://github.com/spheroid-music/claude-project-template),
which holds the files the skills expect (AGENTS.md, STATE.md, features.json, `scripts/check`…).
Projects made from the template install this plugin automatically on first open.

## Install by hand

In Claude Code:

```
/plugin marketplace add spheroid-music/claude-playbook
/plugin install playbook@claude-playbook
```

Update later with `/plugin marketplace update claude-playbook`.

## Skills

| Command | What it does |
| --- | --- |
| `/playbook:agent-audit` | Audit the project's agent setup: AGENTS.md length and truth, settings, hooks, sandbox, skills, plugin version, and stale instructions |
| `/playbook:blindspots` | Find what the user hasn't thought about yet: hidden decisions, risks and unknowns in IDEA.md |
| `/playbook:change` | The change loop for a bug fix or small feature after v1: reproduce or specify, test first, fix, check, update docs and CHANGELOG |
| `/playbook:explain` | Explain a part of the project (code, a decision, a concept) at the user's level, optionally with a short quiz, and save the explanation to docs/explanation/ |
| `/playbook:git-rescue` | Diagnose and fix a git mess safely: read-only diagnosis first, a safety branch, then the smallest fix, asking before anything destructive |
| `/playbook:handoff` | End-of-session handoff: rewrite STATE.md, write today's progress file, commit and push, so the next session (or person) can start cold |
| `/playbook:health` | Periodic health check: dependencies, CI, docs drift, backlog, STATE.md freshness, and a quick security pass |
| `/playbook:idea` | Help turn a rough idea into IDEA.md, the worksheet every later phase reads |
| `/playbook:interview` | Interview the user about the open decisions from IDEA.md and blindspots.md, and record every answer in a file |
| `/playbook:milestone` | The build loop for one milestone: plan, build feature by feature with tests, check, review, document, hand off |
| `/playbook:orient` | Cold-start orientation on a project: read the memory files and code layout, run the checks, and report where things stand before doing any work |
| `/playbook:overnight` | Prepare a guarded unattended run: check it's a good fit, write the goal file, and give the exact command to launch scripts/overnight |
| `/playbook:refactor` | Refactor or migrate safely: define the judge (tests that prove behaviour is unchanged) first, then change in small verified steps |
| `/playbook:release` | Cut a release: pick the SemVer version from CHANGELOG, move Unreleased into a dated section, tag, and create the GitHub release |
| `/playbook:replan` | Re-plan the remaining milestones when reality has diverged from PLAN.md: something was harder, a prototype changed the picture, or priorities moved |
| `/playbook:retro` | Short retrospective after a milestone: what slowed us down, and which fixes to the loop (tests, checks, scripts, AGENTS.md rules) would prevent it |
| `/playbook:review` | Run the read-only review panel on a milestone or branch: write the diff to a file, pick reviewers by risk, verify findings, fix blocking ones, at most 3 rounds |
| `/playbook:scaffold` | Turn the approved SPEC.md into PLAN.md, features.json, decision records and a filled-in AGENTS.md, so building can start |
| `/playbook:scope` | Expand scope safely: run a delta blind-spot pass and interview for the new feature set, update SPEC.md through a decision record, and plan migrations first |
| `/playbook:ship` | Ship the current branch through a pull request: check, push, open the PR, wait for CI, merge only when green and the user agrees |
| `/playbook:spec` | Write or update SPEC.md from IDEA.md, the blind-spot pass, prototypes and the interview |
| `/playbook:stress-test` | Attack SPEC.md with fresh eyes before any code exists: ambiguity, contradictions, untestable criteria, missing failure cases |
| `/playbook:v1-audit` | Pre-release audit for v1 (or any major release): every acceptance criterion proven, docs true, records current, nothing secret, clean install works |

`ship`, `overnight` and `release` run only when you type them; Claude won't start them on its own.

## Reviewer agents

Read-only (Read, Grep, Glob). Each one checks a single failure mode and must cite `path:line` for every finding.

| Agent | Failure mode | Model |
| --- | --- | --- |
| `review-spec` | Doesn't do what SPEC.md says | Sonnet |
| `review-docs-drift` | Written memory no longer matches the code | Sonnet |
| `review-data-integrity` | User data lost or corrupted | Sonnet |
| `review-failure-modes` | Breaks on a bad day (errors, network, concurrency, latency) | Sonnet |
| `review-experience` | Works but confusing or unpleasant to use | Sonnet |
| `review-adversary` | The cheapest way it fails | Opus |

## The order things happen in

New project: `idea` → `blindspots` → `interview` → `spec` → `stress-test` → `scaffold`.
Build: `milestone` → `review` → `handoff` → `ship` (and `retro`, `replan`, `overnight`).
After v1: `v1-audit` → `release`; then `change`, `scope`, `refactor`, `orient`, `health`, `agent-audit`.
Any time: `git-rescue`, `explain`.

The full guide lives in Izzy's Obsidian vault (Claude/Outputs/Project Playbook).

## Developing

See [AGENTS.md](../../AGENTS.md). Run `scripts/check` before committing.

## License

MIT
