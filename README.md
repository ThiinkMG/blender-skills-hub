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

## Edits and changes

The main reference for changing this repo. Same loop every time:

> **Edit `skills/` and `catalog/categories.json` → run `python scripts/build-catalog.py` → commit and push → run `.\install.ps1` to refresh your local copy.**

Never hand-edit `SKILLS-CATALOG.md`, `catalog/catalog.json` or `hub/blender-skills-hub/references/SKILLS-CATALOG.md` — the build script regenerates all three.

### Which file to edit

| I want to… | Edit | Then |
|---|---|---|
| Add a skill | new folder `skills/<name>/SKILL.md` (frontmatter `name`, `description`, and ideally `metadata.domain: blender`, `triggers`, `related-skills`) + add `<name>` to a group in `catalog/categories.json` | rebuild |
| Remove a skill | delete `skills/<name>/` + remove it from `categories.json` | rebuild |
| Rename a skill | rename the folder **and** the `name:` in its frontmatter, update `categories.json` and any `related-skills` that mention it | rebuild |
| Change what a skill does | `skills/<name>/SKILL.md` (its description feeds the catalog's "What it does" and "Best use") | rebuild |
| Change a skill's group, areas or best-use text | `catalog/categories.json` (`groups` for the group, `overrides` for one skill) | rebuild |
| Add a creative area or group | `areas_legend` / `groups` in `categories.json` | rebuild |
| Change how the planner talks, asks or plans | `hub/blender-skills-hub/SKILL.md` | install |
| Add or change a workflow recipe | `hub/blender-skills-hub/references/workflow-recipes.md` | install |
| Change what gets written into projects | `scripts/deploy.py` (shared helpers in `scripts/hublib.py`) | install |
| Change shared docs the skills link to | `skills/references/` | rebuild |

### Step by step

```powershell
cd blender-skills-hub
git pull                                 # start from the latest
# ...make your edits...
python scripts/build-catalog.py          # regenerates the catalog; warns about problems
git add -A
git commit -m "Add <skill> / change <thing>"
git push
.\install.ps1                            # refresh ~/.claude/skills/blender-skills-hub
```

`build-catalog.py` prints:
- `Uncategorized (...)` — a skill folder exists but isn't in any group in `categories.json`. It still appears in the catalog, under *Uncategorized*.
- `Listed in categories.json but not in the library (...)` — a name in `categories.json` has no folder (typo, or a removed skill).

Fix both before committing.

### After a change: projects

Projects keep their own copies, so a change here does not reach them on its own. In the project,
run `/blender-skills-hub` again and ask to update, or directly:

```powershell
python "$HOME\.claude\skills\blender-skills-hub\scripts\deploy.py" --project . --skills <name> --force
```

`--force` replaces the project's copy with the new one; `--dry-run` shows what would change;
`--remove <name>` takes a skill out. The project's `blender-skills/SKILLS-CATALOG.md` is rewritten
each time.

### Updating from upstream

The skills come from [arjun988/blender-skills](https://github.com/arjun988/blender-skills). To pull their changes:

1. Clone or pull that repo.
2. Copy its `.claude/skills/` over `skills/` (your own added skills stay; check deleted or renamed ones).
3. Write its commit hash into `skills/UPSTREAM-COMMIT`.
4. Rebuild, fix any warnings, commit, push, install.

### Contributing

Fork, make the change following the loop above, run `build-catalog.py` with no warnings, and open
a pull request that says which skills or files changed and why.

## License

MIT. Skills © blender-skills contributors (see `skills/UPSTREAM-LICENSE`); hub, catalog and scripts are added on top.
