"""Regenerate SKILLS-CATALOG.md and catalog/catalog.json from skills/*/SKILL.md + catalog/categories.json.

Usage: python scripts/build-catalog.py [--library PATH]
Run after adding, removing or editing skills.
"""
import argparse
import json
import shutil
from pathlib import Path

from hublib import REPO, build_rows, render_catalog

ap = argparse.ArgumentParser()
ap.add_argument("--library", type=Path, default=REPO / "skills")
a = ap.parse_args()

rows, missing = build_rows(a.library)
md = render_catalog(rows, "Blender Skills Catalog")
(REPO / "SKILLS-CATALOG.md").write_text(md, encoding="utf-8")
(REPO / "catalog" / "catalog.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
# In the repo the hub skill lives in hub/blender-skills-hub/; once installed, REPO is the hub itself.
ref = (REPO / "hub" / "blender-skills-hub" / "references") if (REPO / "hub").is_dir() else (REPO / "references")
ref.mkdir(parents=True, exist_ok=True)
shutil.copy(REPO / "SKILLS-CATALOG.md", ref / "SKILLS-CATALOG.md")

unc = [r["name"] for r in rows if r["group"] == "Uncategorized"]
print(f"{len(rows)} skills catalogued.")
if unc:
    print("Uncategorized (add them to catalog/categories.json):", ", ".join(unc))
if missing:
    print("Listed in categories.json but not in the library:", ", ".join(missing))
