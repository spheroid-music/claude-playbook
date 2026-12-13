---
name: release
description: "Cut a release: pick the SemVer version from CHANGELOG, move Unreleased into a dated section, tag, and create the GitHub release. Use when changes on main are ready to release."
argument-hint: "[version]"
disable-model-invocation: true
---

Recommended: Sonnet, low effort.

1. On `main`, up to date, clean, and `scripts/check` passing. Otherwise stop.
2. **Version.** $ARGUMENTS if given. Otherwise read Unreleased: breaking (Removed, or Changed
   that breaks users) → major; Added → minor; only Fixed/Security → patch. Before 1.0.0,
   breaking changes bump the minor. Confirm with the user.
3. **CHANGELOG.** Rename `## [Unreleased]` to `## [X.Y.Z] - YYYY-MM-DD`, add a fresh empty
   Unreleased above it, and update the comparison links at the bottom if the file has them.
4. Bump the version in the project's manifest if it has one (package.json, pyproject.toml…).
5. Commit `Release X.Y.Z` on a `release/X.Y.Z` branch and ship it through a PR (`/playbook:ship`).
6. After merge: `git switch main && git pull && git tag -a vX.Y.Z -m "X.Y.Z" && git push origin vX.Y.Z`,
   then `gh release create vX.Y.Z --notes-from-tag` or with the CHANGELOG section as notes.
7. For a major version: archive SPEC.md and PLAN.md to `docs/history/` and start the next ones.
