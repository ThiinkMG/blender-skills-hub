# Blender Skills Hub

One command to plan a Blender workflow for any project and install only the Blender skills it needs.

`/blender-skills-hub` → reads your project → asks a few questions → designs a single- or multi-skill
workflow (modeling, texturing, rigging, animation, VFX, lighting, film, post, game export) →
recommends skills (Core / Recommended / Optional) and any of your other skills that fit →
**waits for your OK** → copies the skills into the project and writes a `blender-skills/` folder
with the full catalog and the plan.

Built on the 94 skills from [arjun988/blender-skills](https://github.com/arjun988/blender-skills) (MIT).

## Install

```powershell
git clone https://github.com/ThiinkMG/blender-skills-hub
cd blender-skills-hub
.\install.ps1            # add -AlsoGlobal to make every Blender skill available in all projects
```

Needs Python 3.10+ (stdlib only) and, for the skills to do real work, a Blender MCP connection.

## Use

In any project: `/blender-skills-hub` (or "set up blender skills for this project").

What lands in the project after you approve:

```
<project>/
├── .claude/skills/<chosen skills>/   + references/ (shared docs)
└── blender-skills/
    ├── SKILLS-CATALOG.md   all skills, installed ones ticked
    ├── WORKFLOW-PLAN.md    phases, skills per phase, first prompt
    └── installed.json
```

Run it again in the same project to add or remove skills.

## Repo layout

| Path | What |
|---|---|
| `skills/` | the skill library (one folder per skill + shared `references/`) |
| `hub/blender-skills-hub/` | the hub skill itself (SKILL.md, workflow recipes, catalog copy) |
| `catalog/categories.json` | groups, disciplines, creative areas, best-use lines (hand-edited) |
| `SKILLS-CATALOG.md` | generated master table |
| `scripts/build-catalog.py` | regenerate the catalog |
| `scripts/deploy.py` | install/remove skills in a project (`--dry-run`, `--remove`, `--force`) |

## Add or remove skills

1. Add a folder with a `SKILL.md` to `skills/` (or delete one).
2. Put its name in a group in `catalog/categories.json`.
3. `python scripts/build-catalog.py` → `.\install.ps1`.

Updating from upstream: copy the new `.claude/skills/` from arjun988/blender-skills over `skills/`,
update `skills/UPSTREAM-COMMIT`, rebuild the catalog.

## License

MIT. Skills © blender-skills contributors (see `skills/UPSTREAM-LICENSE`); hub, catalog and scripts are added on top.
