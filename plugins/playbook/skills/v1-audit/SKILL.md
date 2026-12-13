---
name: v1-audit
description: "Pre-release audit for v1 (or any major release): every acceptance criterion proven, docs true, records current, nothing secret, clean install works. Use before tagging a 1.0 or major version."
---

Recommended: Opus, high effort.

Write `docs/design/release-audit.md` as you go, one section per item.

1. **Criteria.** Every feature in features.json passes and lists a test or evidence. Spot-check
   five at random by reading the test: does it really prove the AC?
2. **Fresh clone.** Clone into a temp directory, follow README and `docs/how-to/setup.md`
   exactly, and run `scripts/check`. Note every step that didn't work as written.
3. **Docs.** Launch `playbook:review-docs-drift` on the whole repo (not just a diff).
4. **Decisions.** Every proposed record is accepted or rejected. The index is current.
5. **Secrets.** Search the history: `git log -p | grep -iE "(api[_-]?key|secret|token|password)\s*[:=]"`.
   Check that .env files were never committed. If anything was, stop and tell the user (rotating
   the key comes before any history rewrite).
6. **Agent setup.** Run `/doctor` and the agent-audit checklist (`/playbook:agent-audit`).
7. **CHANGELOG.** Unreleased describes the release in user terms.
8. Report: ready or not, with a short list of what's blocking. Next: `/playbook:release`.
