# Blender Skills Catalog

94 Blender skills, grouped by discipline. Regenerate with `python scripts/build-catalog.py` after adding or removing skills.

## Creative areas

| Area | Covers |
|---|---|
| Ideation | concepting, art direction, world and genre lock |
| Pre-production | references, briefs, blockouts, planning |
| 3D Modeling | polygon, sculpt and procedural modeling |
| 2D / Stylized | 2D looks, pixel, cel, illustration-style output |
| Texturing & Shading | UVs, materials, baking, look dev |
| Rigging & Animation | rigs, weights, keyframes, cycles |
| Simulation | cloth, rigid/soft body, destruction |
| VFX | particles, smoke, fire, FX setups |
| Lighting & Rendering | lights, cameras, render settings |
| Film & Cinematics | shot language, cameras, sequences |
| Post-production | compositing, grading, delivery passes |
| Game Dev | game-ready assets, budgets, LODs, collision |
| Engine & Code Integration | export to Unity/Unreal/Godot, pipeline scripting |
| Level & World Design | layout, set dressing, environmental storytelling |
| QA & Pipeline | validation, naming, ship/no-ship gates |

## Direction & Pipeline

*Discipline:* Production direction · *Phase:* Start / end of every job

| Skill | What it does | Best use | Creative areas | Pairs with |
|---|---|---|---|---|
| `blender-director` | Use when starting any Blender asset task, planning a production pipeline, coordinating multiple disciplines, or matching a reference photo/concept art. | Always start here for any multi-step job: writes the production brief and picks the skills. | Ideation, Pre-production, QA & Pipeline | blender-modeler, hard-surface, prop-artist, vehicle-artist, environment-artist, character-artist, asset-optimization, export-pipeline, qa-review |
| `qa-review` | Production QA gate for Blender assets using viewport screenshots, validation checklists, naming audits, and ship/no-ship verdicts via MCP. | Last gate before export or delivery: screenshots, checklist, ship/no-ship. | Ideation, Pre-production, QA & Pipeline | asset-optimization, export-pipeline, blender-director, lookdev |
| `scene-assembly` | Large scene layout in Blender with collections, linking, overrides, streaming-friendly organization, and set assembly via MCP. | Organize big scenes: collections, linked libraries, overrides, streaming-friendly sets. | Level & World Design, Pre-production, QA & Pipeline | environment-artist, set-dressing, blender-modeler, lighting, qa-review |

## Modeling

*Discipline:* 3D modeling · *Phase:* Blockout -> detail

| Skill | What it does | Best use | Creative areas | Pairs with |
|---|---|---|---|---|
| `archviz` | Architectural visualization in Blender for interiors/exteriors with real-world scale, camera composition, PBR materials, and still/animation delivery via MCP. | Build the geometry for the asset type named in the skill. | 3D Modeling, Lighting & Rendering, Film & Cinematics | environment-artist, materials, lighting, camera-cinematography, rendering, compositing, lookdev |
| `blender-modeler` | Core Blender modeling specialist for Edit Mode, modifiers, collections, precision modeling, and scene organization. | Use for general 3D modeling, blockouts, cleanup, non-destructive workflows, and scene structure in Blender via MCP. | 3D Modeling, Pre-production, Game Dev | hard-surface, environment-artist, asset-optimization, uv-workflow |
| `character-artist` | AAA character modeling for human anatomy, stylization, facial topology, clothing, hair, and animation-ready meshes. | Use for game characters, facial expressions, and production character assets in Blender via MCP. | 3D Modeling, Pre-production, Game Dev | sculpting, retopology, rigging, uv-workflow, materials |
| `creature-artist` | AAA creature modeling for fantasy, aliens, monsters, and organic creature design with believable anatomy and movement. | Use for creature blockouts, muscle flow, bone structure, and animation-ready creature assets in Blender via MCP. | 3D Modeling, Pre-production, Game Dev | sculpting, retopology, rigging, character-artist |
| `environment-artist` | AAA environment art for modular kits, buildings, terrain, vegetation, architecture, and scene composition. | Use for game-optimized environments, storytelling through space, and modular asset pipelines in Blender via MCP. | 3D Modeling, Pre-production, Game Dev | geometry-nodes, procedural-modeling, materials, lighting |
| `hard-surface` | AAA hard surface modeling for sci-fi, industrial, military, vehicles, weapons, robotics, and mechanical props. | Use for boolean/bevel workflows, panel lines, greebles, chamfers, and manufacturing-accurate surfaces in Blender via MCP. | 3D Modeling, Pre-production, Game Dev | blender-modeler, materials, uv-workflow, asset-optimization, vehicle-artist, prop-artist |
| `prop-artist` | Everyday and hero prop modeling for furniture, tools, household objects, kitbash parts, and readable game props. | Use when hard-surface is too sci-fi/mechanical and the asset is a grounded prop. | 3D Modeling, Pre-production, Game Dev | blender-modeler, hard-surface, materials, uv-workflow, asset-optimization, set-dressing |
| `vegetation-artist` | Vegetation and foliage authoring for Blender including trees, plants, grass cards, canopy LODs, and game-friendly leaf atlases via MCP. | Build the geometry for the asset type named in the skill. | 3D Modeling, Pre-production, Game Dev | environment-artist, geometry-nodes, materials, lod-pipeline, procedural-modeling |
| `vehicle-artist` | Dedicated vehicle modeling for cars, trucks, aircraft, ships, boats, mechs, and transit assets with proportion, panel flow, and game LOD awareness in Blender via MCP. | Build the geometry for the asset type named in the skill. | 3D Modeling, Pre-production, Game Dev | hard-surface, blender-modeler, materials, lod-pipeline, collision-proxy, export-pipeline |

## Sculpt, Topology & Procedural

*Discipline:* 3D modeling (advanced) · *Phase:* Detail -> clean topology

| Skill | What it does | Best use | Creative areas | Pairs with |
|---|---|---|---|---|
| `geometry-nodes` | Blender Geometry Nodes for procedural modeling, scatter systems, vegetation, buildings, pipes, cables, and reusable node groups. | Use for procedural asset generation and instancing pipelines via MCP. | 3D Modeling, Game Dev | procedural-modeling, environment-artist, blender-modeler |
| `procedural-modeling` | Procedural asset creation for rocks, buildings, vegetation, roads, terrain, pipes, cables, and sci-fi panels using Geometry Nodes and modifier-based workflows in Blender via MCP. | High-detail sculpting, animation-ready retopo, or node-driven procedural assets. | 3D Modeling, Game Dev | geometry-nodes, environment-artist, blender-modeler |
| `retopology` | Production retopology for animation-ready, low-poly, quad-dominant meshes with proper edge loops and efficient polygon flow. | Use after sculpting or high-poly modeling before rigging and UV work in Blender via MCP. | 3D Modeling, Game Dev | character-artist, creature-artist, sculpting, uv-workflow |
| `sculpting` | Blender sculpting for organic and hard surface detail using Dyntopo, multiresolution, brushes, alpha workflow, wrinkles, and damage. | Use when high-frequency surface detail is needed before retopology in Blender via MCP. | 3D Modeling, Game Dev | retopology, character-artist, creature-artist, blender-modeler |

## Surfacing

*Discipline:* Texturing & shading · *Phase:* After topology is locked

| Skill | What it does | Best use | Creative areas | Pairs with |
|---|---|---|---|---|
| `hair-groom` | Hair and fur grooming in Blender using curves, particle hair, geometry nodes, and game hair-card workflows. | Use for characters, creatures, and real-time hair cards via MCP. | Texturing & Shading, Game Dev | character-artist, creature-artist, materials, texture-workflow, rendering |
| `lookdev` | Look development loop for Blender assets combining materials, lighting, camera, and screenshot comparison until shading reads correctly via MCP. | Unwrap, texture, bake and shade assets; iterate the look until it reads. | Texturing & Shading, Game Dev | materials, lighting, rendering, camera-cinematography, compositing, qa-review |
| `materials` | Blender PBR and stylized material creation for metal, wood, concrete, fabric, glass, dirt, rust, and procedural shaders. | Use for look development, material reuse, and production shading in Blender via MCP. | Texturing & Shading, Game Dev | texture-workflow, uv-workflow, lighting, rendering |
| `texture-workflow` | Production texture workflow for atlases, baking AO/curvature/normal/roughness maps, decals, and texture memory optimization. | Use for game-ready texture pipelines in Blender via MCP. | Texturing & Shading, Game Dev | uv-workflow, materials, asset-optimization |
| `uv-workflow` | Production UV unwrapping for seam placement, UV packing, texel density, UDIM, lightmap UVs, and modular UV layouts. | Use when preparing meshes for texturing and engine export in Blender via MCP. | Texturing & Shading, Game Dev | texture-workflow, materials, export-pipeline |

## Rigging & Animation

*Discipline:* Rigging & animation · *Phase:* After final topology

| Skill | What it does | Best use | Creative areas | Pairs with |
|---|---|---|---|---|
| `animation` | Game-ready animation in Blender including walk/run/idle cycles, combat, mechanical animation, camera animation, constraints, Graph Editor, and NLA workflows via MCP. | Rig deforming or mechanical assets and animate cycles, combat or shots. | Rigging & Animation, Film & Cinematics, Game Dev | rigging, blender-modeler, export-pipeline |
| `rigging` | Production rigging in Blender with armatures, IK/FK, constraints, weight painting, mechanical rigs, facial rigs, and drivers. | Use before animation on deforming assets via MCP. | Rigging & Animation, Film & Cinematics, Game Dev | animation, character-artist, blender-modeler |

## Simulation & VFX

*Discipline:* Simulation & effects · *Phase:* Shot / gameplay FX pass

| Skill | What it does | Best use | Creative areas | Pairs with |
|---|---|---|---|---|
| `cloth-sim` | Garment blockout, cloth simulation, pin groups, and bake to shape keys or caches for characters and props in Blender via MCP. | Cloth, rigid/soft body, destruction and particle/smoke/fire effects. | Simulation, VFX, Film & Cinematics | character-artist, physics-sim, materials, animation, export-pipeline |
| `physics-sim` | Rigid body, soft body, and destruction setups in Blender including constraints, cell fracture debris, and baked caches via MCP. | Cloth, rigid/soft body, destruction and particle/smoke/fire effects. | Simulation, VFX, Film & Cinematics | vfx-fx, cloth-sim, animation, export-pipeline, collision-proxy |
| `vfx-fx` | Cinematic and game VFX in Blender including smoke, fire, particles, trails, and Geometry Nodes FX setups via MCP. | Cloth, rigid/soft body, destruction and particle/smoke/fire effects. | Simulation, VFX, Film & Cinematics | geometry-nodes, physics-sim, materials, lighting, rendering, compositing |

## Lighting, Camera & Render

*Discipline:* Lighting & cinematography · *Phase:* Look dev -> final frames

| Skill | What it does | Best use | Creative areas | Pairs with |
|---|---|---|---|---|
| `camera-cinematography` | Cinematic camera work in Blender including framing, lenses, composition, camera animation, and shot language beyond basic rendering setup via MCP. | Light scenes, frame shots, render stills/animation and composite the result. | Film & Cinematics, Pre-production, Lighting & Rendering | rendering, lighting, animation, compositing, lookdev |
| `compositing` | Blender compositor workflows for beauty stacks, render passes, color grade, glare, and delivery outputs via MCP. | Light scenes, frame shots, render stills/animation and composite the result. | Post-production, VFX, Film & Cinematics | rendering, lighting, lookdev, camera-cinematography, vfx-fx |
| `lighting` | Cinematic and game lighting in Blender including three-point lighting, HDRI, horror lighting, volumetrics, rim lighting, and mood-driven illumination. | Use for look development and scene atmosphere via MCP. | Lighting & Rendering, Film & Cinematics, Post-production | rendering, materials, realistic-style, horror-style |
| `rendering` | Blender rendering with Cycles and Eevee including sampling, denoising, camera setup, render passes, color management, and render optimization. | Use for final output and look validation via MCP. | Lighting & Rendering, Film & Cinematics, Post-production | lighting, materials, realistic-style, stylized-style |

## Layout & Set Dressing

*Discipline:* Level & environment layout · *Phase:* Scene assembly

| Skill | What it does | Best use | Creative areas | Pairs with |
|---|---|---|---|---|
| `set-dressing` | Set dressing and environmental storytelling placement for interiors and exteriors using prop density, narrative clusters, and readability rules via MCP. | Dress spaces with props that tell a story and stay readable. | Level & World Design, Film & Cinematics, Game Dev | prop-artist, scene-assembly, environment-artist, horror-style, qa-review |

## Optimization & Game Export

*Discipline:* Game-ready delivery · *Phase:* Before export

| Skill | What it does | Best use | Creative areas | Pairs with |
|---|---|---|---|---|
| `asset-optimization` | Validates and optimizes Blender assets for polycount, topology, UV efficiency, material count, naming, collections, and game-ready performance. | Use before export on all production assets via MCP. | Game Dev, Engine & Code Integration, QA & Pipeline | export-pipeline, blender-modeler, uv-workflow |
| `collision-proxy` | Collision proxy authoring for games including UCX/UHX naming, convex hulls, capsules, and simple collider meshes in Blender via MCP. | Hit budgets, build LODs and collision, then export cleanly to the target engine. | Game Dev, Engine & Code Integration, QA & Pipeline | lod-pipeline, unity-export, unreal-export, asset-optimization, physics-sim |
| `export-pipeline` | Production export from Blender to FBX, GLTF, OBJ, USD, and Alembic with scale, pivot, rotation, normals, materials, animation, and collision verification via MCP. | Hit budgets, build LODs and collision, then export cleanly to the target engine. | Game Dev, Engine & Code Integration, QA & Pipeline | asset-optimization, blender-modeler, materials |
| `godot-export` | Godot-specific Blender export favoring GLTF/GLB with correct scale, materials, animation clips, and collision shapes via MCP. | Hit budgets, build LODs and collision, then export cleanly to the target engine. | Game Dev, Engine & Code Integration, QA & Pipeline | export-pipeline, lod-pipeline, collision-proxy, asset-optimization, materials |
| `lod-pipeline` | Dedicated LOD generation, naming, screen-size targets, and validation for game meshes in Blender via MCP. | Hit budgets, build LODs and collision, then export cleanly to the target engine. | Game Dev, Engine & Code Integration, QA & Pipeline | asset-optimization, export-pipeline, unity-export, unreal-export, collision-proxy |
| `unity-export` | Unity-specific Blender export for scale, axis, materials, humanoid/generic rigs, LODs, and collision import via MCP. | Hit budgets, build LODs and collision, then export cleanly to the target engine. | Game Dev, Engine & Code Integration, QA & Pipeline | export-pipeline, lod-pipeline, collision-proxy, asset-optimization, materials |
| `unreal-export` | Unreal Engine-specific Blender export for FBX scale, LODs, UCX collision, sockets, materials, and skeletal mesh workflows via MCP. | Hit budgets, build LODs and collision, then export cleanly to the target engine. | Game Dev, Engine & Code Integration, QA & Pipeline | export-pipeline, lod-pipeline, collision-proxy, asset-optimization, materials |

## Art Styles

*Discipline:* Art direction (style) · *Phase:* Style lock, applied through every pass

| Skill | What it does | Best use | Creative areas | Pairs with |
|---|---|---|---|---|
| `anime-style` | Anime and cel-shaded art direction for Blender with hard color breaks, toon shaders, clean silhouettes, and anime proportion language. | Lock one visual style and apply its rules on top of any modeling/surfacing skill. | Ideation, 2D / Stylized, Texturing & Shading, Lighting & Rendering | stylized-style, materials, rendering, character-artist, compositing |
| `cartoon-style` | Cartoon art direction for Blender with squash-stretch readable shapes, bold colors, and graphic silhouettes for games and animation. | Lock one visual style and apply its rules on top of any modeling/surfacing skill. | Ideation, 2D / Stylized, Texturing & Shading, Lighting & Rendering | stylized-style, anime-style, materials, rendering, character-artist |
| `chibi-style` | Chibi and SD proportion art direction for Blender characters with oversized heads, simplified anatomy, and cute silhouette rules. | Lock one visual style and apply its rules on top of any modeling/surfacing skill. | Ideation, 2D / Stylized, Texturing & Shading, Lighting & Rendering | anime-style, cartoon-style, character-artist, stylized-style |
| `comic-book-style` | Comic book and graphic-novel art direction for Blender with ink-line emphasis, halftone cues, and high-contrast framing. | Lock one visual style and apply its rules on top of any modeling/surfacing skill. | Ideation, 2D / Stylized, Texturing & Shading, Lighting & Rendering | stylized-style, materials, rendering, compositing, camera-cinematography |
| `frutiger-aero-style` | Frutiger Aero art direction for Blender with glossy skeuomorphism, aqua UI cues, nature-tech optimism, and mid-2000s futurism. | Lock one visual style and apply its rules on top of any modeling/surfacing skill. | Ideation, 2D / Stylized, Texturing & Shading, Lighting & Rendering | neon-retrofuturism, materials, lighting, environment-artist, lookdev |
| `hand-painted-style` | Hand-painted texture art direction for Blender with brushwork albedo, soft value transitions, and stylized PBR restraint. | Lock one visual style and apply its rules on top of any modeling/surfacing skill. | Ideation, 2D / Stylized, Texturing & Shading, Lighting & Rendering | stylized-style, texture-workflow, materials, lookdev |
| `hd-2d-style` | HD-2D art direction combining pixel characters/sprites with 3D environments, depth of field, and theatrical lighting. | Lock one visual style and apply its rules on top of any modeling/surfacing skill. | Ideation, 2D / Stylized, Texturing & Shading, Lighting & Rendering | pixel-art-style, environment-artist, camera-cinematography, lighting, compositing |
| `isometric-style` | Isometric and strategy-game art direction for Blender including diorama framing, true-iso camera setup, readable silhouettes, and tile asset rules. | Lock one visual style and apply its rules on top of any modeling/surfacing skill. | Ideation, 2D / Stylized, Texturing & Shading, Lighting & Rendering | camera-cinematography, environment-artist, lowpoly-style, scene-assembly, rendering |
| `lowpoly-style` | Low-poly art direction for Blender inspired by PS1/PS2, Lethal Company, Mouthwashing, and Fear to Fathom. | Use for readable silhouettes, minimal polygons, simple materials, and strong atmosphere. | Ideation, 2D / Stylized, Texturing & Shading, Lighting & Rendering | environment-artist, materials, export-pipeline, horror-style |
| `manga-style` | Manga-inspired art direction for Blender emphasizing monochrome value design, speed lines, screentone feel, and manga panel staging. | Lock one visual style and apply its rules on top of any modeling/surfacing skill. | Ideation, 2D / Stylized, Texturing & Shading, Lighting & Rendering | anime-style, comic-book-style, compositing, camera-cinematography |
| `minimalist-style` | Minimalist and abstract-leaning art direction for Blender with reduced forms, limited palettes, and negative space. | Lock one visual style and apply its rules on top of any modeling/surfacing skill. | Ideation, 2D / Stylized, Texturing & Shading, Lighting & Rendering | stylized-style, materials, camera-cinematography, lookdev |
| `neon-retrofuturism` | Neon, vaporwave, synthwave, and retrofuturistic mood/art direction for Blender with grid horizons, chrome, and dusk palettes. | Lock one visual style and apply its rules on top of any modeling/surfacing skill. | Ideation, 2D / Stylized, Texturing & Shading, Lighting & Rendering | sci-fi-punk-worlds, lighting, materials, compositing, environment-artist |
| `noir-style` | Noir art direction for Blender with high-contrast lighting, wet streets, silhouettes, and monochrome or limited-color grading. | Lock one visual style and apply its rules on top of any modeling/surfacing skill. | Ideation, 2D / Stylized, Texturing & Shading, Lighting & Rendering | camera-cinematography, lighting, compositing, materials, lookdev |
| `painterly-style` | Painterly art direction spanning watercolor and oil-painting looks for Blender using soft edges, pigment texture, and illustrative lighting. | Lock one visual style and apply its rules on top of any modeling/surfacing skill. | Ideation, 2D / Stylized, Texturing & Shading, Lighting & Rendering | hand-painted-style, stylized-style, materials, compositing, rendering |
| `pixel-art-style` | Pixel-art and texel-constrained art direction for Blender assets destined for pixel rendering, low-res textures, or HD-2D-adjacent pixel reads. | Lock one visual style and apply its rules on top of any modeling/surfacing skill. | Ideation, 2D / Stylized, Texturing & Shading, Lighting & Rendering | lowpoly-style, retro-8bit-style, retro-16bit-style, hd-2d-style, materials |
| `realistic-style` | Photorealistic AAA art direction for Blender including photogrammetry cleanup, real-world scale, high-poly workflows, PBR accuracy, and scan optimization. | Use for cinematic and AAA game realism. | Ideation, 2D / Stylized, Texturing & Shading, Lighting & Rendering | texture-workflow, rendering, materials, uv-workflow |
| `retro-16bit-style` | Retro 16-bit art direction for Blender-assisted SNES/Genesis-era color richness, dither cues, and sprite-like clarity. | Lock one visual style and apply its rules on top of any modeling/surfacing skill. | Ideation, 2D / Stylized, Texturing & Shading, Lighting & Rendering | pixel-art-style, retro-8bit-style, materials, lookdev |
| `retro-8bit-style` | Retro 8-bit art direction for Blender-assisted pixel/low-res aesthetics inspired by NES-era constraints. | Lock one visual style and apply its rules on top of any modeling/surfacing skill. | Ideation, 2D / Stylized, Texturing & Shading, Lighting & Rendering | pixel-art-style, retro-16bit-style, lowpoly-style, materials |
| `stop-motion-craft-style` | Stop-motion and craft aesthetics for Blender including claymation, paper craft, and handmade physical-material cues. | Lock one visual style and apply its rules on top of any modeling/surfacing skill. | Ideation, 2D / Stylized, Texturing & Shading, Lighting & Rendering | materials, lighting, camera-cinematography, character-artist, mascot-puppet-horror |
| `stylized-style` | Stylized art direction for Blender with shape language, exaggeration, color harmony, NPR rendering, and hand-painted asset workflows. | Use for non-photorealistic game and animation projects. | Ideation, 2D / Stylized, Texturing & Shading, Lighting & Rendering | materials, rendering, lowpoly-style, environment-artist |
| `vector-style` | Vector-clean art direction for Blender with flat fills, sharp silhouettes, and UI-like graphic clarity. | Lock one visual style and apply its rules on top of any modeling/surfacing skill. | Ideation, 2D / Stylized, Texturing & Shading, Lighting & Rendering | minimalist-style, cartoon-style, materials, rendering |
| `visual-console-eras` | Visual era art direction for Blender covering PS1–PS5 stylistic cues, retro arcade, DOS, CRT, VHS, and film-grain presentation. | Lock one visual style and apply its rules on top of any modeling/surfacing skill. | Ideation, 2D / Stylized, Post-production | lowpoly-style, psx-horror-style, realistic-style, compositing, materials |
| `voxel-style` | Voxel and Minecraft-adjacent art direction for Blender with block grid modeling, limited palettes, and chunk-friendly assets. | Lock one visual style and apply its rules on top of any modeling/surfacing skill. | Ideation, 2D / Stylized, Texturing & Shading, Lighting & Rendering | lowpoly-style, environment-artist, materials, geometry-nodes |

## Horror Aesthetics

*Discipline:* Art direction (horror) · *Phase:* Style lock, applied through every pass

| Skill | What it does | Best use | Creative areas | Pairs with |
|---|---|---|---|---|
| `analog-found-footage-horror` | Analog, VHS, CRT, and found-footage horror aesthetics for Blender shots including camera imperfections and documentary framing. | Pick the horror sub-genre look and its lighting, material and staging rules. | Ideation, Film & Cinematics, Post-production | horror-style, psx-horror-style, camera-cinematography, compositing, lighting |
| `body-horror-style` | Body horror art direction for Blender focusing on flesh wrongness, mutation, fusion, and visceral material storytelling. | Pick the horror sub-genre look and its lighting, material and staging rules. | Ideation, Lighting & Rendering, Film & Cinematics, Level & World Design | horror-style, creature-artist, sculpting, materials, character-artist |
| `cosmic-eldritch-horror` | Cosmic, eldritch, and Lovecraftian horror art direction for Blender with non-Euclidean cues, impossible scale, and incomprehensible forms. | Pick the horror sub-genre look and its lighting, material and staging rules. | Ideation, Lighting & Rendering, Film & Cinematics, Level & World Design | horror-style, creature-artist, lighting, vfx-fx, compositing |
| `dream-weirdcore-style` | Dreamcore, weirdcore, and traumacore-inspired art direction for Blender with nostalgic wrongness, liminal nostalgia, and surreal childhood spaces. | Pick the horror sub-genre look and its lighting, material and staging rules. | Ideation, Lighting & Rendering, Film & Cinematics, Level & World Design | liminal-space-style, surreal-mood, horror-style, compositing, lighting |
| `folk-horror-style` | Folk horror art direction for Blender with rural ritual uncanny, pastoral daylight dread, and community-wrongness storytelling. | Pick the horror sub-genre look and its lighting, material and staging rules. | Ideation, Lighting & Rendering, Film & Cinematics, Level & World Design | horror-style, environment-artist, set-dressing, vegetation-artist, materials |
| `horror-style` | Psychological horror art direction for Blender assets inspired by Silent Hill, Resident Evil, Chilla's Art, Fear to Fathom, and Iron Lung. | Use for sparse industrial environments, analog aesthetics, and tension-driven lighting. | Ideation, Lighting & Rendering, Film & Cinematics, Level & World Design | lighting, environment-artist, lowpoly-style, materials |
| `indie-horror-aesthetics` | Indie horror aesthetic pack for Blender covering Silent Hill, Fear to Fathom, Puppet Combo, corporate horror, cabin/forest/hospital horror, and related looks. | Pick the horror sub-genre look and its lighting, material and staging rules. | Ideation, Lighting & Rendering, Film & Cinematics, Level & World Design | horror-style, psx-horror-style, liminal-space-style, environment-artist, lighting |
| `liminal-space-style` | Liminal space and Backrooms art direction for Blender with empty transitional architecture, wrong familiarity, and endless repetition. | Pick the horror sub-genre look and its lighting, material and staging rules. | Ideation, Lighting & Rendering, Film & Cinematics, Level & World Design | horror-style, environment-artist, lighting, materials, scene-assembly |
| `mascot-puppet-horror` | Mascot and puppet horror art direction for Blender with cheerful brand characters made wrong, felt/foam materials, and uncanny performance. | Pick the horror sub-genre look and its lighting, material and staging rules. | Ideation, Lighting & Rendering, Film & Cinematics, Level & World Design | horror-style, stop-motion-craft-style, character-artist, psx-horror-style, materials |
| `psx-horror-style` | PS1/PSX-era horror art direction combining low-poly affine textures, limited color depth, fog, and psychological horror staging for Blender assets. | Pick the horror sub-genre look and its lighting, material and staging rules. | Ideation, Lighting & Rendering, Film & Cinematics, Level & World Design | horror-style, lowpoly-style, lighting, materials, camera-cinematography, compositing |

## Moods

*Discipline:* Art direction (mood) · *Phase:* Style lock / lighting pass

| Skill | What it does | Best use | Creative areas | Pairs with |
|---|---|---|---|---|
| `brutalist-mood` | Brutalist and concrete-monument mood direction for Blender architecture and scenes with raw concrete, monumental scale, and austere composition. | Layer an emotional tone on top of a style and world. | Ideation, Lighting & Rendering, Level & World Design | archviz, environment-artist, materials, camera-cinematography, minimalist-style |
| `cozy-wholesome-mood` | Cozy, cute, wholesome, relaxing, and peaceful mood direction for Blender assets and scenes. | Layer an emotional tone on top of a style and world. | Ideation, Lighting & Rendering, Level & World Design | stylized-style, lighting, set-dressing, materials, camera-cinematography |
| `dark-gritty-mood` | Dark, grim, gritty, rusty, abandoned, decayed, industrial, lonely, and melancholic mood direction for Blender. | Layer an emotional tone on top of a style and world. | Ideation, Lighting & Rendering, Level & World Design | horror-style, materials, lighting, set-dressing, environment-artist |
| `dream-surreal-mood` | Dreamlike, surreal, mysterious, mystical, hopeful, and chaotic mood direction for Blender scenes. | Layer an emotional tone on top of a style and world. | Ideation, Lighting & Rendering, Level & World Design | dream-weirdcore-style, lighting, vfx-fx, compositing, camera-cinematography |

## Worlds & Characters

*Discipline:* World-building · *Phase:* Ideation / pre-production

| Skill | What it does | Best use | Creative areas | Pairs with |
|---|---|---|---|---|
| `apocalypse-worlds` | Apocalyptic and dystopian world art direction for Blender including post-apocalyptic, zombie, alien invasion, post-human, dystopian, and utopian contrast sets. | Set the setting or character archetype language before modeling starts. | Ideation, Pre-production, Level & World Design | environment-artist, prop-artist, materials, set-dressing, vehicle-artist |
| `biome-worlds` | Biome and setting art direction for Blender covering underwater, desert, arctic, jungle, underground, and floating-island environments. | Set the setting or character archetype language before modeling starts. | Ideation, Pre-production, Level & World Design | environment-artist, vegetation-artist, lighting, materials, scene-assembly |
| `character-archetypes` | Character archetype art direction for Blender covering fantasy races, horror creatures, roles (knight, assassin, detective), and body types (mecha, android, chibi, etc.). | Set the setting or character archetype language before modeling starts. | Ideation, Pre-production, Level & World Design | character-artist, creature-artist, anime-style, realistic-style, materials |
| `fantasy-worlds` | Fantasy world-building art direction for Blender covering medieval, high fantasy, dark fantasy, and urban fantasy asset language. | Set the setting or character archetype language before modeling starts. | Ideation, Pre-production, Level & World Design | environment-artist, prop-artist, materials, vegetation-artist, creature-artist |
| `historical-worlds` | Historical and period world art direction for Blender including Western, pirate, samurai/ninja, Viking, ancient Egypt/Greece/Rome, Victorian, modern, and military eras. | Set the setting or character archetype language before modeling starts. | Ideation, Pre-production, Level & World Design | environment-artist, prop-artist, character-artist, materials, set-dressing |
| `sci-fi-punk-worlds` | Sci-fi and punk world art direction for Blender including hard sci-fi, space, cyberpunk, steampunk, dieselpunk, atompunk, solarpunk, biopunk, and clockpunk. | Set the setting or character archetype language before modeling starts. | Ideation, Pre-production, Level & World Design | hard-surface, environment-artist, vehicle-artist, materials, vfx-fx, neon-retrofuturism |

## Game Genres

*Discipline:* Game & level design · *Phase:* Ideation / layout

| Skill | What it does | Best use | Creative areas | Pairs with |
|---|---|---|---|---|
| `genre-action-combat` | Art direction for action, hack-and-slash, beat 'em up, and fighting-game readable combat spaces and prop language in Blender. | Apply genre readability rules (cover, hazards, landmarks) to spaces and props. | Ideation, Level & World Design, Game Dev | environment-artist, prop-artist, camera-cinematography, vfx-fx |
| `genre-card-party-idle` | Art direction for card games, deck builders, party games, idle/incremental, educational, and rhythm game presentational spaces in Blender. | Apply genre readability rules (cover, hazards, landmarks) to spaces and props. | Ideation, Level & World Design, Game Dev | prop-artist, camera-cinematography, materials, lookdev, minimalist-style |
| `genre-metroidvania-roguelike` | Art direction for metroidvania, roguelike, and roguelite games in Blender with biome gates, room modules, and run-readable props. | Apply genre readability rules (cover, hazards, landmarks) to spaces and props. | Ideation, Level & World Design, Game Dev | environment-artist, scene-assembly, materials, biome-worlds |
| `genre-narrative-vn` | Art direction for visual novel, interactive movie, walking simulator, and story-driven presentation spaces in Blender. | Apply genre readability rules (cover, hazards, landmarks) to spaces and props. | Ideation, Film & Cinematics, Level & World Design | camera-cinematography, lighting, set-dressing, archviz, compositing |
| `genre-open-world-sandbox` | Art direction for open world and sandbox games in Blender with biome landmarks, traversable scale, and discovery props. | Apply genre readability rules (cover, hazards, landmarks) to spaces and props. | Ideation, Level & World Design, Game Dev | biome-worlds, environment-artist, vegetation-artist, scene-assembly, lod-pipeline |
| `genre-puzzle-platformer` | Art direction for puzzle and platformer games in Blender with readable interactables, jump volumes, and clear hazard language. | Apply genre readability rules (cover, hazards, landmarks) to spaces and props. | Ideation, Level & World Design, Game Dev | environment-artist, prop-artist, materials, camera-cinematography |
| `genre-racing-sports` | Art direction for racing and sports games in Blender with track landmarks, stadium kits, and high-speed readability. | Apply genre readability rules (cover, hazards, landmarks) to spaces and props. | Ideation, Level & World Design, Game Dev | vehicle-artist, environment-artist, materials, camera-cinematography |
| `genre-rpg` | Art direction for RPG, JRPG, CRPG, ARPG, and MMORPG worlds in Blender including loot rarity reads and region identity. | Apply genre readability rules (cover, hazards, landmarks) to spaces and props. | Ideation, Level & World Design, Game Dev | fantasy-worlds, environment-artist, prop-artist, character-artist, materials |
| `genre-shooter` | Art direction for FPS, TPS, shooter, battle royale, and extraction-shooter maps and props in Blender with sightline and cover language. | Apply genre readability rules (cover, hazards, landmarks) to spaces and props. | Ideation, Level & World Design, Game Dev | environment-artist, hard-surface, prop-artist, collision-proxy, scene-assembly |
| `genre-soulslike` | Art direction for soulslike games in Blender with monumental melancholy spaces, fog gates, bonfire landmarks, and lethal readability. | Apply genre readability rules (cover, hazards, landmarks) to spaces and props. | Ideation, Level & World Design, Game Dev | dark-gritty-mood, fantasy-worlds, environment-artist, lighting, set-dressing |
| `genre-stealth` | Art direction for stealth-game spaces in Blender with shadow volumes, patrol-friendly layouts, and concealment materials. | Apply genre readability rules (cover, hazards, landmarks) to spaces and props. | Ideation, Level & World Design, Game Dev | environment-artist, lighting, materials, scene-assembly |
| `genre-strategy-sim` | Art direction for strategy, RTS, turn-based strategy, tower defense, MOBA, city builder, colony sim, and simulation games in Blender. | Apply genre readability rules (cover, hazards, landmarks) to spaces and props. | Ideation, Level & World Design, Game Dev | isometric-style, environment-artist, prop-artist, scene-assembly, vegetation-artist |
| `genre-survival` | Art direction for survival and survival-horror gameplay spaces in Blender emphasizing resource props, crafting readability, and tension routes. | Apply genre readability rules (cover, hazards, landmarks) to spaces and props. | Ideation, Level & World Design, Game Dev | environment-artist, prop-artist, horror-style, set-dressing, biome-worlds |

## Index by creative area

- **Ideation** (58): `blender-director`, `qa-review`, `anime-style`, `cartoon-style`, `chibi-style`, `comic-book-style`, `frutiger-aero-style`, `hand-painted-style`, `hd-2d-style`, `isometric-style`, `lowpoly-style`, `manga-style`, `minimalist-style`, `neon-retrofuturism`, `noir-style`, `painterly-style`, `pixel-art-style`, `realistic-style`, `retro-16bit-style`, `retro-8bit-style`, `stop-motion-craft-style`, `stylized-style`, `vector-style`, `visual-console-eras`, `voxel-style`, `analog-found-footage-horror`, `body-horror-style`, `cosmic-eldritch-horror`, `dream-weirdcore-style`, `folk-horror-style`, `horror-style`, `indie-horror-aesthetics`, `liminal-space-style`, `mascot-puppet-horror`, `psx-horror-style`, `brutalist-mood`, `cozy-wholesome-mood`, `dark-gritty-mood`, `dream-surreal-mood`, `apocalypse-worlds`, `biome-worlds`, `character-archetypes`, `fantasy-worlds`, `historical-worlds`, `sci-fi-punk-worlds`, `genre-action-combat`, `genre-card-party-idle`, `genre-metroidvania-roguelike`, `genre-narrative-vn`, `genre-open-world-sandbox`, `genre-puzzle-platformer`, `genre-racing-sports`, `genre-rpg`, `genre-shooter`, `genre-soulslike`, `genre-stealth`, `genre-strategy-sim`, `genre-survival`
- **Pre-production** (18): `blender-director`, `qa-review`, `scene-assembly`, `blender-modeler`, `character-artist`, `creature-artist`, `environment-artist`, `hard-surface`, `prop-artist`, `vegetation-artist`, `vehicle-artist`, `camera-cinematography`, `apocalypse-worlds`, `biome-worlds`, `character-archetypes`, `fantasy-worlds`, `historical-worlds`, `sci-fi-punk-worlds`
- **3D Modeling** (13): `archviz`, `blender-modeler`, `character-artist`, `creature-artist`, `environment-artist`, `hard-surface`, `prop-artist`, `vegetation-artist`, `vehicle-artist`, `geometry-nodes`, `procedural-modeling`, `retopology`, `sculpting`
- **2D / Stylized** (23): `anime-style`, `cartoon-style`, `chibi-style`, `comic-book-style`, `frutiger-aero-style`, `hand-painted-style`, `hd-2d-style`, `isometric-style`, `lowpoly-style`, `manga-style`, `minimalist-style`, `neon-retrofuturism`, `noir-style`, `painterly-style`, `pixel-art-style`, `realistic-style`, `retro-16bit-style`, `retro-8bit-style`, `stop-motion-craft-style`, `stylized-style`, `vector-style`, `visual-console-eras`, `voxel-style`
- **Texturing & Shading** (27): `hair-groom`, `lookdev`, `materials`, `texture-workflow`, `uv-workflow`, `anime-style`, `cartoon-style`, `chibi-style`, `comic-book-style`, `frutiger-aero-style`, `hand-painted-style`, `hd-2d-style`, `isometric-style`, `lowpoly-style`, `manga-style`, `minimalist-style`, `neon-retrofuturism`, `noir-style`, `painterly-style`, `pixel-art-style`, `realistic-style`, `retro-16bit-style`, `retro-8bit-style`, `stop-motion-craft-style`, `stylized-style`, `vector-style`, `voxel-style`
- **Rigging & Animation** (2): `animation`, `rigging`
- **Simulation** (3): `cloth-sim`, `physics-sim`, `vfx-fx`
- **VFX** (4): `cloth-sim`, `physics-sim`, `vfx-fx`, `compositing`
- **Lighting & Rendering** (39): `archviz`, `camera-cinematography`, `lighting`, `rendering`, `anime-style`, `cartoon-style`, `chibi-style`, `comic-book-style`, `frutiger-aero-style`, `hand-painted-style`, `hd-2d-style`, `isometric-style`, `lowpoly-style`, `manga-style`, `minimalist-style`, `neon-retrofuturism`, `noir-style`, `painterly-style`, `pixel-art-style`, `realistic-style`, `retro-16bit-style`, `retro-8bit-style`, `stop-motion-craft-style`, `stylized-style`, `vector-style`, `voxel-style`, `body-horror-style`, `cosmic-eldritch-horror`, `dream-weirdcore-style`, `folk-horror-style`, `horror-style`, `indie-horror-aesthetics`, `liminal-space-style`, `mascot-puppet-horror`, `psx-horror-style`, `brutalist-mood`, `cozy-wholesome-mood`, `dark-gritty-mood`, `dream-surreal-mood`
- **Film & Cinematics** (22): `archviz`, `animation`, `rigging`, `cloth-sim`, `physics-sim`, `vfx-fx`, `camera-cinematography`, `compositing`, `lighting`, `rendering`, `set-dressing`, `analog-found-footage-horror`, `body-horror-style`, `cosmic-eldritch-horror`, `dream-weirdcore-style`, `folk-horror-style`, `horror-style`, `indie-horror-aesthetics`, `liminal-space-style`, `mascot-puppet-horror`, `psx-horror-style`, `genre-narrative-vn`
- **Post-production** (5): `compositing`, `lighting`, `rendering`, `visual-console-eras`, `analog-found-footage-horror`
- **Game Dev** (39): `blender-modeler`, `character-artist`, `creature-artist`, `environment-artist`, `hard-surface`, `prop-artist`, `vegetation-artist`, `vehicle-artist`, `geometry-nodes`, `procedural-modeling`, `retopology`, `sculpting`, `hair-groom`, `lookdev`, `materials`, `texture-workflow`, `uv-workflow`, `animation`, `rigging`, `set-dressing`, `asset-optimization`, `collision-proxy`, `export-pipeline`, `godot-export`, `lod-pipeline`, `unity-export`, `unreal-export`, `genre-action-combat`, `genre-card-party-idle`, `genre-metroidvania-roguelike`, `genre-open-world-sandbox`, `genre-puzzle-platformer`, `genre-racing-sports`, `genre-rpg`, `genre-shooter`, `genre-soulslike`, `genre-stealth`, `genre-strategy-sim`, `genre-survival`
- **Engine & Code Integration** (7): `asset-optimization`, `collision-proxy`, `export-pipeline`, `godot-export`, `lod-pipeline`, `unity-export`, `unreal-export`
- **Level & World Design** (34): `scene-assembly`, `set-dressing`, `body-horror-style`, `cosmic-eldritch-horror`, `dream-weirdcore-style`, `folk-horror-style`, `horror-style`, `indie-horror-aesthetics`, `liminal-space-style`, `mascot-puppet-horror`, `psx-horror-style`, `brutalist-mood`, `cozy-wholesome-mood`, `dark-gritty-mood`, `dream-surreal-mood`, `apocalypse-worlds`, `biome-worlds`, `character-archetypes`, `fantasy-worlds`, `historical-worlds`, `sci-fi-punk-worlds`, `genre-action-combat`, `genre-card-party-idle`, `genre-metroidvania-roguelike`, `genre-narrative-vn`, `genre-open-world-sandbox`, `genre-puzzle-platformer`, `genre-racing-sports`, `genre-rpg`, `genre-shooter`, `genre-soulslike`, `genre-stealth`, `genre-strategy-sim`, `genre-survival`
- **QA & Pipeline** (10): `blender-director`, `qa-review`, `scene-assembly`, `asset-optimization`, `collision-proxy`, `export-pipeline`, `godot-export`, `lod-pipeline`, `unity-export`, `unreal-export`
