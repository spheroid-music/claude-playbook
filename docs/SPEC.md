# Claude playbook starter kit: Spec

## Goal

Turn the three-part Claude project playbook (Obsidian: `Claude/Outputs/Project Playbook/`) from prompts you copy by hand into tooling. Every new project starts pre-wired, and every playbook step is one slash command. The guide then explains the commands instead of holding the prompts.

## Users and context

One person (Izzy): a solo developer on Arch Linux, new to git, on GitHub as `spheroid-music`, using Claude Code with Opus and Sonnet (never Fable). Projects vary in stack, so the core is stack-agnostic.

## Deliverables

Two public GitHub repos under `spheroid-music`:

1. **`claude-playbook`**: a Claude Code plugin marketplace holding one plugin, `playbook`. It contains the skills (one per playbook step) and the reviewer agents. Improving it once updates every project.
2. **`claude-project-template`**: a GitHub template repo. Each new project is created from it, with `AGENTS.md`, settings, hooks, CI, scripts and the docs skeleton already in place.

## Requirements

### Must

- R1. Every prompt in Parts 1–3 is available as a `/playbook:<name>` skill that writes its output to a file, never only to the chat.
- R2. Reviewer agents are read-only, have `model:` set, and read the diff from a file that the review skill writes.
- R3. One gate, `scripts/check`, runs the project's own checks plus consistency checks. The same script is called by the git pre-commit hook, GitHub Actions CI, and the unattended `Stop` hook.
- R4. Project memory doesn't grow without limit: `STATE.md` (short, rewritten each session) plus `progress/<date>-<slug>.md` (one append-only file per session). A `SessionStart` hook injects `scripts/status` output.
- R5. Planning and building use different guardrails. Normal settings allow editing `SPEC.md`. Build and overnight runs add `settings.build.json`, which denies editing `SPEC.md` and the decision records.
- R6. The sandbox is strict: no unsandboxed fallback, fails if unavailable, `.env*` and `secrets/` denied for reads.
- R7. `scripts/overnight` launches a guarded unattended run: clean-tree check, a dedicated worktree, build settings, default caps of $5 and 60 turns, sleep inhibited, notifications to desktop (`notify-send`) and phone (ntfy), and a morning report written to a file.
- R8. Merges go only through pull requests with green CI (`/playbook:ship`). A git-rescue skill and how-to cover recovery.
- R9. Scripts are Python 3 stdlib, with thin Bash entry points. No third-party dependencies.
- R10. Everything works for a project with no stack chosen yet: checks pass on an empty template.

### Should

- R11. `features.json` entries can list tests and evidence; `check` warns when a passing feature has neither.
- R12. Decision records use MADR 4 (YAML front matter: status, date). `scripts/new-adr` creates the next numbered record.
- R13. Every playbook skill states its recommended model and effort.

### Won't (v1)

Stack presets (web, C++, scripts), visual baselines, an approval-packet generator, GitHub Issues as backlog, runtime pinning, a status line.

## Acceptance criteria

- AC-1. `claude plugin validate` passes for the plugin.
- AC-2. In a fresh copy of the template, `scripts/check` exits 0.
- AC-3. `check` fails when an acceptance criterion in `SPEC.md` has no `features.json` entry, when a feature references a missing criterion, when the decision index in `docs/decisions/README.md` is stale, or when `CLAUDE.md` is anything but `@AGENTS.md`.
- AC-4. `scripts/status` prints a status of 30 lines or fewer.
- AC-5. The Stop gate blocks stopping when checks fail, only when `PLAYBOOK_UNATTENDED=1`, and gives up after 3 tries.
- AC-6. `scripts/overnight --dry-run` prints the exact `claude` command with caps and settings, and refuses to start on a dirty tree.
- AC-7. The script tests in `tests/playbook/` pass.

## Decisions

- Two repos, not one: a template copy freezes each project at its creation date, while a plugin updates everywhere. Executable checks live in the template so CI and the pre-commit hook can run them without Claude.
- Plain git hooks installed by `scripts/install-hooks` instead of the `pre-commit` framework: no extra tool to install.
- The plugin is named `playbook` so commands read `/playbook:milestone`.

## Open questions

- Branch protection on a free account works for public repos. Revisit if a project needs to be private.
