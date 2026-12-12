---
name: blender-router
description: >
  Routes any Blender 3D task (character rigging/Rigify, facial shape keys, sculpting, retopology/UV, hard-surface modeling, PBR materials, texture baking, stylized NPR, geometry nodes, hair, clothing, lighting, animation, simulation, rendering, game optimization, export) to the exact sibling Blender skill. Read this first for Blender work, then load only the matched sibling SKILL.md files on demand.
---

# Blender Pro 3D Skill Router

> **Skill location.** Resolve the selected skill by ID in the active client. In a checkout of this repository, read `../../../blender/skills/<skill-name>/SKILL.md` relative to this file. Only load the relevant guides. If the skill is unavailable, tell the user which dependency is missing.

| Skill | Scope |
| :--- | :--- |
| `blender-addon-development` | Write Blender 5.3 add-ons as extensions - blender_manifest.toml, operators/panels/menus/property... |
| `blender-animation` | Animation in Blender 5.3 - slotted/layered actions and the channelbag API, Python keyframing, F-curves, game... |
| `blender-asset-qa` | Mandatory review gate for any mesh or asset created or edited in Blender |
| `blender-character-rigging` | Character rigging in Blender 5.3 - Rigify metarig fit/generate, bone naming/roll/collections, DEF/MCH/control... |
| `blender-clothing` | Game clothing in Blender 5.3 - garments from body regions (ease offset, thickness), skin-weight transfer,... |
| `blender-core` | Foundation for any Blender 5.2+ task an agent drives - running bpy via MCP (live) or headless CLI, context... |
| `blender-environment-kits` | Game environments in Blender 5.3 - terrain from noise or heightmaps (erosion, terraces, play areas,... |
| `blender-export-pipelines` | Export from Blender 5.3 with verified presets - Roblox (FBX/glTF, cages, R15, SurfaceAppearance), Unity (FBX,... |
| `blender-facial-shapekeys` | Facial rigs and shape keys in Blender 5.3 - ARKit 52 blendshapes, visemes for lip-sync, sculpting expressions,... |
| `blender-game-optimization` | Optimize Blender assets for real-time engines - triangle/material/texture/bone budgets per platform (mobile,... |
| `blender-geometry-nodes` | Geometry Nodes in Blender 5.3 - fields, domains, attributes, instancing, zones (simulation/repeat/for-each),... |
| `blender-hair-grooming` | Hair and fur in Blender 5.3 - hair curves on a surface, guides + interpolated children with the bundled hair... |
| `blender-hardsurface-modeling` | Hard-surface and prop modeling in Blender 5.3 - blockout-to-detail flow, non-destructive modifier stacks... |
| `blender-lighting-lookdev` | Lighting, cameras and look-dev in Blender 5.3 - studio 3-point and product lighting, HDRI environments, sun/sky... |
| `blender-pbr-materials` | Physically based materials in Blender 5.3 - metal/roughness rules, Principled BSDF inputs, color spaces (sRGB... |
| `blender-pipeline-automation` | Automate Blender 5.3 at scale - headless CLI flags, batch convert/inventory/run-any-skill-script over folders... |
| `blender-rendering` | Render with Blender 5.3 Cycles/EEVEE/Workbench - quality presets, GPU setup, adaptive sampling, denoising,... |
| `blender-retopology-uv` | Retopology and UVs in Blender 5.3 - auto retopo (Quadriflow, Decimate, planar), deformation edge flow, seams,... |
| `blender-scene-setup` | Set up and audit Blender scenes the way studios do - units and real-world scale, collection layout, naming... |
| `blender-sculpting` | Sculpting in Blender 5.3 - base-to-detail workflow, voxel remesh, dyntopo, multires, 5.x brush types,... |
| `blender-simulation` | Physics in Blender 5.3 - rigid bodies (density mass, shapes, bake to keys), classic cloth presets and pinning,... |
| `blender-stylized-npr` | Stylized / NPR looks in Blender 5.3 - toon and cel shading (bands, shadow tint, rim, hard specular), anime... |
| `blender-texture-baking` | Bake texture maps in Blender 5.3 Cycles - high-to-low normal maps with cage/extrusion, AO, curvature, ID,... |
| `blender-texturing` | Texture authoring in Blender 5.3 - smart-material layers (edge wear, cavity grime, dust, rust, roughness... |
| `blender-time-of-day` | Time of day and atmosphere in Blender 5.3 - measured sky + sun for dawn, morning, noon, golden hour, sunset,... |
| `blender-video-editing` | Video in Blender 5.3 - Video Sequencer edits from Python (clips, image sequences, crossfades, titles, music... |
| `blender-weather-fx` | Weather effects in Blender 5.3 - looping Geometry Nodes rain, snow, dust, ash and embers with ground hits and... |
| `blender-workflow-recipes` | End-to-end Blender 5.3 playbooks chaining the blender-* skills with QA gates - game props (mid-poly,... |
