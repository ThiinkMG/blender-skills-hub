"""Copy chosen Blender skills into a project and write its blender-skills/ catalog folder.

Only run after the user has approved the plan (the hub skill asks first).

Usage:
  python deploy.py --project "F:/path/to/game" --skills blender-director,hard-surface,unity-export
  python deploy.py --project ... --skills ... --plan plan.md     # also saves the approved workflow plan
  python deploy.py --project ... --remove psx-horror-style        # take skills back out
  python deploy.py --project ... --dry-run ...                    # show what would change

Writes:
  <project>/.claude/skills/<skill>/            the skills (+ shared references/ folder)
  <project>/blender-skills/SKILLS-CATALOG.md   full table, installed ones marked
  <project>/blender-skills/WORKFLOW-PLAN.md    the approved plan (when --plan is given)
  <project>/blender-skills/installed.json      what is installed and from where
Existing skill folders are never overwritten unless --force.
"""
import argparse
import json
import shutil
import sys
from datetime import date
from pathlib import Path

from hublib import REPO, build_rows, render_catalog

ap = argparse.ArgumentParser()
ap.add_argument("--project", type=Path, required=True)
ap.add_argument("--skills", default="", help="comma-separated skill names to add")
ap.add_argument("--remove", default="", help="comma-separated skill names to remove")
ap.add_argument("--library", type=Path, default=REPO / "skills")
ap.add_argument("--plan", type=Path)
ap.add_argument("--force", action="store_true")
ap.add_argument("--dry-run", action="store_true")
a = ap.parse_args()

lib, proj = a.library.resolve(), a.project.resolve()
if not proj.is_dir():
    sys.exit(f"Project folder not found: {proj}")
dest = proj / ".claude" / "skills"
out = proj / "blender-skills"
rows, _ = build_rows(lib)
known = {r["name"] for r in rows}

add = [s.strip() for s in a.skills.split(",") if s.strip()]
rem = [s.strip() for s in a.remove.split(",") if s.strip()]
bad = [s for s in add if s not in known]
if bad:
    sys.exit("Unknown skills: " + ", ".join(bad))

state_file = out / "installed.json"
state = json.loads(state_file.read_text(encoding="utf-8")) if state_file.exists() else {"skills": []}
installed = set(state["skills"])
log = []


def act(msg, fn):
    log.append(msg)
    if not a.dry_run:
        fn()


for s in add:
    target = dest / s
    if target.exists() and not a.force:
        log.append(f"skip  {s} (already in project)")
        installed.add(s)
        continue
    act(f"add   {s}", lambda s=s, t=target: (t.exists() and shutil.rmtree(t), shutil.copytree(lib / s, t)))
    installed.add(s)

if add and (lib / "references").is_dir():
    act("sync  references/ (shared docs the skills link to)",
        lambda: shutil.copytree(lib / "references", dest / "references", dirs_exist_ok=True))

for s in rem:
    if s in installed and (dest / s).exists():
        act(f"remove {s}", lambda s=s: shutil.rmtree(dest / s))
    installed.discard(s)

if not a.dry_run:
    out.mkdir(parents=True, exist_ok=True)
    (out / "SKILLS-CATALOG.md").write_text(
        render_catalog(rows, f"Blender Skills — {proj.name}", installed), encoding="utf-8")
    if a.plan:
        shutil.copy(a.plan, out / "WORKFLOW-PLAN.md")
    state.update(skills=sorted(installed), library=str(lib), updated=str(date.today()))
    state_file.write_text(json.dumps(state, indent=2), encoding="utf-8")

print(("DRY RUN\n" if a.dry_run else "") + "\n".join(log))
print(f"{len(installed)} Blender skills in {dest}")
print(f"Catalog: {out / 'SKILLS-CATALOG.md'}")
