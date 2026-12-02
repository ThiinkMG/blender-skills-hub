# Workflow Recipes & Routing

Ready-made workflows built from the pack. Each line is a phase: **lead** → supporting · ends when.
Start every multi-step job with `blender-director` (production brief), end with `qa-review`.

## Routing rules

- **Sequential by default:** style/world/genre lock → blockout → detail → topology → UV → materials/lookdev → (rig → animate) → (FX/sim) → light/camera/render → (composite) → optimize → export → QA.
- **Can run in parallel:** material prototyping during UVs (separate collection); lighting while optimizing a duplicate; collision proxies while LODs generate; mood/world reference gathering during blockout.
- **Never parallel:** retopology before sculpt is final · rigging before topology is locked · export before `asset-optimization` + `qa-review` · engine export before the LOD/collision plan when the engine needs them.
- **One primary style** (`*-style`, `visual-console-eras`, `neon-retrofuturism`, horror packs) + optional one mood + one world + one genre.
- **Engine export:** Unity → `unity-export` · Unreal → `unreal-export` (cm scale, UCX) · Godot → `godot-export` (GLB) · unknown/multi → `export-pipeline`.

## Game assets

**A. Game-ready hard-surface prop**
1. `blender-director` → style skill · brief + budget
2. `hard-surface` (or `prop-artist` for grounded props) → `blender-modeler` · blockout approved
3. `uv-workflow` → `texture-workflow` · texel density hit
4. `materials` + `lookdev` → style skill · reads at game distance
5. `asset-optimization` → `lod-pipeline`, `collision-proxy` · within budget
6. engine export skill → `qa-review` · ship verdict

**B. Character (game)**
1. `blender-director` → `character-archetypes`, style skill
2. `character-artist` → `sculpting` · silhouette + anatomy approved
3. `retopology` · animation-ready loops
4. `uv-workflow` → `texture-workflow` → `materials`; `hair-groom` (cards for real-time)
5. `rigging` → `animation` (idle/walk/run/attack); `cloth-sim` baked if needed
6. `asset-optimization` → `lod-pipeline` → engine export → `qa-review`

**C. Creature** — as B with `creature-artist`; add `body-horror-style` / `cosmic-eldritch-horror` for horror.

**D. Vehicle** — `vehicle-artist` (+ `hard-surface`) → UV/texture/materials → `rigging` (wheels, doors) → `animation` → LOD/collision → export.

**E. Modular environment kit / level**
1. `blender-director` → world pack + genre skill + mood
2. `environment-artist` (grid, modular pieces) → `procedural-modeling` / `geometry-nodes` for repeats
3. `vegetation-artist` for foliage; `texture-workflow` (trim sheets/atlases) → `materials`
4. `scene-assembly` → `set-dressing` (storytelling) → `lighting`
5. `asset-optimization` → `lod-pipeline` + `collision-proxy` → engine export → `qa-review`

**F. Horror game look (e.g. PSX)** — `psx-horror-style` or `indie-horror-aesthetics` + `dark-gritty-mood` + `genre-survival` layered on A/B/E; `lowpoly-style` rules for budgets; `lighting` for fog/darkness.

## Film, animation & renders

**G. Cinematic shot / trailer**
1. `blender-director` → style + mood · shot list
2. assets via A–E · `scene-assembly` + `set-dressing`
3. `camera-cinematography` (lenses, framing, moves) → `animation`
4. `vfx-fx`, `physics-sim`, `cloth-sim` · baked caches
5. `lighting` → `rendering` (Cycles/Eevee, passes)
6. `compositing` (grade, glare, outputs) · optional outside-pack video skill to edit/caption/export (needs OK)

**H. Archviz still/animation** — `archviz` → `materials` + `lookdev` → `lighting` (HDRI) → `camera-cinematography` → `rendering` → `compositing`.

**I. Product / hero render** — `prop-artist` or `hard-surface` → `materials` + `lookdev` → `lighting` → `camera-cinematography` → `rendering` → `compositing`.

**J. Stylized / 2D-looking output** — pick one: `anime-style`, `cartoon-style`, `comic-book-style`, `manga-style`, `painterly-style`, `hand-painted-style`, `pixel-art-style`, `hd-2d-style`, `retro-8bit-style`, `retro-16bit-style`, `vector-style`; then `materials` (toon/NPR) → `lighting` → `rendering` → `compositing`.

**K. Stop-motion / craft look** — `stop-motion-craft-style` + `animation` (stepped timing) + `materials` (clay/paper) + `camera-cinematography`.

## Simulation & FX

**L. Destruction** — `physics-sim` (cell fracture, constraints) → `vfx-fx` (dust/debris) → `rendering` → `compositing`.
**M. Garments** — `cloth-sim` (pins, bake to shape keys) after `character-artist` + `rigging`.

## Ideation only (no modeling yet)

**N. Concept/world lock** — `blender-director` + world pack + genre + style + mood → produce a production brief and reference board; stop before modeling.

## Typical outside-pack integrations (always ask first)

| Phase | Kind of skill/tool that may help |
|---|---|
| Project setup / game context | game-studio or workflow-tailoring skills, project context docs |
| References from video | video-watching / transcript skills |
| Animation library | Mixamo or similar MCP (character animation import) |
| Engine import | Unreal / Unity / Godot skills or MCPs |
| Trailer / reel edit | ffmpeg / video-editing skills |
| Session notes | session-logging skills |
| Secrets (API keys for tools) | secrets-management skills |
