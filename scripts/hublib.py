"""Shared helpers for the Blender Skills Hub scripts (stdlib only)."""
from __future__ import annotations

import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SHARED_DIRS = {"references"}  # shared folders, not skills; skills link to ../references/


def read_frontmatter(skill_md: Path) -> dict:
    text = skill_md.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    data: dict = {}
    if not m:
        return data
    for line in m.group(1).splitlines():
        kv = re.match(r"^\s*([A-Za-z0-9_-]+):\s*(.*)$", line)
        if kv and kv.group(2):
            data[kv.group(1)] = kv.group(2).strip().strip('"').strip("'")
    return data


def list_skills(library: Path) -> dict[str, dict]:
    skills = {}
    for d in sorted(library.iterdir()):
        md = d / "SKILL.md"
        if d.is_dir() and d.name not in SHARED_DIRS and md.exists():
            fm = read_frontmatter(md)
            # Only Blender-pack skills (domain: blender) when scanning a mixed folder
            if fm.get("domain") not in (None, "blender") and "blender" not in fm.get("domain", ""):
                continue
            skills[d.name] = fm
    return skills


def load_categories() -> dict:
    return json.loads((REPO / "catalog" / "categories.json").read_text(encoding="utf-8"))


def build_rows(library: Path) -> list[dict]:
    cats = load_categories()
    skills = list_skills(library)
    placed: dict[str, dict] = {}
    for g in cats["groups"]:
        for s in g["skills"]:
            placed[s] = g
    rows = []
    for name, fm in skills.items():
        g = placed.get(name)
        ov = cats.get("overrides", {}).get(name, {})
        desc = fm.get("description", "")
        first = re.split(r"(?<=\.)\s", desc, maxsplit=1)[0]
        use = re.search(r"Use (?:for|when|before|after)[^.]*\.", desc)
        rows.append({
            "name": name,
            "group": g["name"] if g else "Uncategorized",
            "discipline": g["discipline"] if g else "-",
            "phase": g["phase"] if g else "-",
            "areas": ov.get("areas") or (g["areas"] if g else []),
            "summary": first,
            "best_use": ov.get("best_use") or (use.group(0) if use else (g["best_use"] if g else "")),
            "triggers": fm.get("triggers", ""),
            "related": fm.get("related-skills", ""),
        })
    order = [g["name"] for g in cats["groups"]] + ["Uncategorized"]
    rows.sort(key=lambda r: (order.index(r["group"]), r["name"]))
    missing = sorted(set(placed) - set(skills))
    return rows, missing


def esc(s: str) -> str:
    return s.replace("|", "\\|")


def render_catalog(rows: list[dict], title: str, installed: set[str] | None = None) -> str:
    cats = load_categories()
    out = [f"# {title}", ""]
    out.append(f"{len(rows)} Blender skills, grouped by discipline. "
               + ("**Installed** marks the skills copied into this project's `.claude/skills/`. " if installed is not None else "")
               + "Regenerate with `python scripts/build-catalog.py` after adding or removing skills.")
    out += ["", "## Creative areas", "", "| Area | Covers |", "|---|---|"]
    out += [f"| {a} | {d} |" for a, d in cats["areas_legend"].items()]
    groups: dict[str, list] = {}
    for r in rows:
        groups.setdefault(r["group"], []).append(r)
    for gname, items in groups.items():
        g = next((x for x in cats["groups"] if x["name"] == gname), None)
        out += ["", f"## {gname}", ""]
        if g:
            out.append(f"*Discipline:* {g['discipline']} · *Phase:* {g['phase']}")
            out.append("")
        head = "| " + ("Installed | " if installed is not None else "") + "Skill | What it does | Best use | Creative areas | Pairs with |"
        out.append(head)
        out.append("|" + "---|" * (head.count("|") - 1))
        for r in items:
            mark = ("✅ | " if r["name"] in installed else "  | ") if installed is not None else ""
            out.append(f"| {mark}`{r['name']}` | {esc(r['summary'])} | {esc(r['best_use'])} | "
                       f"{', '.join(r['areas'])} | {esc(r['related'])} |")
    out += ["", "## Index by creative area", ""]
    for area in cats["areas_legend"]:
        names = [f"`{r['name']}`" for r in rows if area in r["areas"]]
        if names:
            out.append(f"- **{area}** ({len(names)}): {', '.join(names)}")
    return "\n".join(out) + "\n"
