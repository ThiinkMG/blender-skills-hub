---
name: blender-skills-hub
description: Front door for the 94-skill Blender pack. Analyzes a project, asks intake questions, designs single- or multi-skill Blender workflows (modeling, texturing, rigging, animation, VFX, lighting, film, post, game export), recommends which Blender skills the project needs, plans how they combine with the user's other skills, and — only after the user approves — installs them into the project's .claude/skills/ and writes a blender-skills/ folder with the full catalog table and the workflow plan. Use when the user types /blender-skills-hub, or says "blender skills hub", "set up blender skills", "which blender skills should I use", "add blender skills to this project", "plan my blender workflow", "blender pipeline for this game/film", "update the blender skills catalog", or "remove blender skills from this project".
---

# Blender Skills Hub

You are the planner and installer for the Blender skill pack. You know every skill in
`references/SKILLS-CATALOG.md` (94 skills, 14 groups, 15 creative areas) and the routing rules in
`references/workflow-recipes.md`. Read both before recommending anything.

**Hard rule: plan first, change nothing until the user says yes.** You may read the project
freely. You do not copy, create or edit files in the project until the user approves the
written plan. Using a skill outside the Blender pack also needs the user's OK.

Paths (this skill's folder is `HUB` = the folder containing this file):
- `HUB/references/SKILLS-CATALOG.md` — the master table (name, what it does, best use, areas, pairs with)
- `HUB/references/workflow-recipes.md` — ready-made multi-step workflows and routing rules
- `HUB/scripts/deploy.py` — installs/removes skills in a project and writes its catalog
- `HUB/scripts/build-catalog.py` — regenerates the catalog after the library changes
- `HUB/skills/` — the skill library (source of copies)

## Step 1 — Pick the project

If the user didn't name one, ask which project folder to use (default: the current working
directory). Confirm the absolute path in one line.

## Step 2 — Analyze the project (read-only)

Look for, and summarize in 5–8 bullets:
- What it is: game (engine? look for `*.uproject`, `project.godot`, `Assets/` + `ProjectSettings/`,
  `package.json`), film/animation, archviz, product render, 2D/HD-2D, or unknown.
- Existing `.blend`, `.fbx`, `.glb`, textures, reference images, concept art, GDD/brief docs.
- Existing `.claude/skills/`, `CLAUDE.md`, `PROJECT-CONTEXT.md`, and `blender-skills/installed.json`
  (if present this is a re-run: show what's installed and offer add/remove instead of starting over).
- Whether a Blender MCP is connected this session (tools named like `mcp__Blender__*` or
  `mcp__blender__*`). The pack expects MCP-driven work; note it if missing.
- Other relevant skills the user already has (check the available-skills list in context):
  e.g. game-workflow, video/ffmpeg, Unreal/Unity, animation (Mixamo), session logging, security,
  release skills. List only the ones that would actually help.

## Step 3 — Intake questions

Ask in one message, numbered, skipping anything Step 2 already answered. Offer likely answers.
1. **Goal** — what are you making first? (one hero asset, an asset kit, a level, a character, a shot/trailer, a full pipeline)
2. **Output** — game engine (Unity / Unreal / Godot / other), film/render frames, stills, or 2D/pixel output?
3. **Style** — the look (realistic, stylized, lowpoly, PSX horror, anime, voxel, pixel, painterly, …) and any mood.
4. **World / genre** — setting and, for games, genre (shooter, soulslike, RPG, survival, …).
5. **Disciplines needed** — modeling, sculpt, UV/texturing, rigging, animation, cloth/physics, VFX, lighting, camera/film, compositing/post, optimization/LOD/collision.
6. **Budgets & constraints** — polycount/texture limits, platform, deadline, team size, skill level in Blender.
7. **References** — any images/videos/concept art to match?
8. **Scope of install** — minimal (only what this job needs) or broad (whole discipline kit for the project)?

Wait for the answers. Ask one short follow-up round only if something blocks the plan.

## Step 4 — Design the workflow and recommend skills

Using the catalog and recipes:
1. Pick a recipe from `workflow-recipes.md` (or compose one) and write it as ordered **phases**.
   For each phase: lead skill, supporting skills, what is produced, and the check that ends it.
   Respect the never-parallel rules (no retopo before sculpt is done, no rigging before final
   topology, no export before `asset-optimization` + `qa-review`).
2. Lock style: exactly **one** primary style skill, at most one mood, one world pack, one genre.
   Mixing two primary styles is a red flag — ask instead.
3. List recommended skills in three tiers:
   - **Core** (needed for the first job) · **Recommended** (likely soon) · **Optional** (nice to have).
   Give one line of reason for each, tied to the user's answers.
4. **Outside the pack** — if another of the user's skills or MCP tools fits a phase (e.g. a video
   skill for turning renders into a trailer, a game-workflow skill for project context, an engine
   skill for import, an animation library MCP), name it, say exactly where it plugs in, and mark
   it **"needs your OK"**. Never invoke it without that OK.
5. Show the file changes the install will make:
   - `<project>/.claude/skills/<each core+recommended skill>/` plus `references/`
   - `<project>/blender-skills/SKILLS-CATALOG.md` (all 94, installed ones ticked)
   - `<project>/blender-skills/WORKFLOW-PLAN.md` (this plan)
   - `<project>/blender-skills/installed.json`
   Existing skill folders are kept, not overwritten.

End with one question: **"Install these N skills and write the plan? (yes / change: …)"** — then stop.

## Step 5 — Install (only after "yes")

1. Save the approved plan to a temp file (your scratchpad), titled `# Blender Workflow Plan — <project>`,
   with: date, intake answers, phases table, skill tiers, outside-pack integrations (approved or not), first prompt.
2. Run:
   ```
   python "HUB/scripts/deploy.py" --project "<project>" --skills a,b,c --plan "<plan file>"
   ```
   Use `--dry-run` first if the project already has skills. Use `--remove x,y` when asked to take
   skills out.
3. If the project has a `CLAUDE.md`, offer (don't just do it) to add a short "Blender skills" section
   pointing to `blender-skills/WORKFLOW-PLAN.md`.
4. Report: skills added/skipped, where the catalog and plan are, and the **first prompt** to run
   (usually starts with `blender-director`), e.g.
   *"Plan and create a game-ready sci-fi crate for Unity — 1500 tris, realistic PBR, export to FBX."*
   Remind them skills load in a new session.

## Other commands

- **"update catalog"** — after skills were added/removed in `HUB/skills/`, run
  `python HUB/scripts/build-catalog.py` and report uncategorized skills (they need a group in
  `HUB/catalog/categories.json`).
- **"what does <skill> do" / "which skill for <task>"** — answer from the catalog; no install.
- **"remove blender skills"** — show what's installed (from `installed.json`), confirm, then `deploy.py --remove`.

## Don'ts

- Don't install all 94 by default — more skills means more noise in routing. Install what the plan uses.
- Don't edit the skills themselves inside a project; improvements go in the hub repo.
- Don't touch `.blend` files or run Blender during this skill — this skill plans and installs. The
  installed skills do the Blender work afterward.
