# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning: [SemVer](https://semver.org/).

## [Unreleased]

## [0.1.2] - 2026-12-22

### Changed

- Updated for Opus 5.6 and Sonnet 5.6.
- `milestone`: recommends Opus at medium effort; runs only the changed tests while working, and
  `scripts/check` before each commit.
- `change`: same testing limit.
- `review`, `overnight`: other agents' objections are judged by their evidence.
- `agent-audit`: adds `/doctor prompt-audit` and steps for a new model.

## [0.1.1] - 2026-12-12

### Changed

- `spec`: full section list and the `- AC-n:` line format.
- `idea`: matches the fuller IDEA.md worksheet.
- `explain`: can explain a milestone's changes (`/playbook:explain M3`).

## [0.1.0] - 2026-12-12

### Added

- 23 skills covering Parts 1–3 of the playbook.
- 6 read-only reviewer agents.
