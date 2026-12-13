"""Static checks for the playbook plugin (Python 3 stdlib only)."""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "playbook"
errors = []


def fm(path):
    m = re.match(r"\A---\n(.*?)\n---\n", path.read_text(), re.S)
    if not m:
        errors.append(f"{path}: no front matter")
        return {}
    return dict(l.split(":", 1) for l in m.group(1).splitlines() if ":" in l)


for f in (ROOT / ".claude-plugin/marketplace.json", PLUGIN / ".claude-plugin/plugin.json"):
    try:
        json.loads(f.read_text())
    except ValueError as e:
        errors.append(f"{f}: {e}")

for d in sorted((PLUGIN / "skills").iterdir()):
    p = d / "SKILL.md"
    meta = fm(p)
    if meta.get("name", "").strip() != d.name:
        errors.append(f"{p}: name must be {d.name}")
    if not meta.get("description", "").strip():
        errors.append(f"{p}: missing description")
    if len(p.read_text().splitlines()) > 150:
        errors.append(f"{p}: over 150 lines")
    if f"/playbook:{d.name}`" not in (ROOT / "README.md").read_text():
        errors.append(f"README.md: skill {d.name} missing from the table")

for p in sorted((PLUGIN / "agents").glob("*.md")):
    meta = fm(p)
    tools = {t.strip() for t in meta.get("tools", "").split(",")}
    if tools - {"Read", "Grep", "Glob"}:
        errors.append(f"{p}: reviewers must be read-only (tools: Read, Grep, Glob)")
    if not meta.get("model", "").strip():
        errors.append(f"{p}: missing model")

if (ROOT / "README.md").read_text().split("## Developing")[0] != (PLUGIN / "README.md").read_text().split("## Developing")[0]:
    errors.append("plugins/playbook/README.md is out of sync with README.md")

if shutil.which("claude"):
    for target in (PLUGIN, ROOT):
        r = subprocess.run(["claude", "plugin", "validate", str(target)], capture_output=True, text=True)
        if r.returncode != 0:
            errors.append(f"claude plugin validate {target.name} failed:\n{r.stdout}{r.stderr}")

for e in errors:
    print("FAIL", e)
print("PASS" if not errors else f"{len(errors)} problem(s)")
sys.exit(1 if errors else 0)
