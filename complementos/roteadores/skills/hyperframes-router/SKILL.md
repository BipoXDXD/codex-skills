---
name: hyperframes-router
description: >
  Routes any HyperFrames HTML-to-video task (making, editing, animating, or rendering videos, launch films, explainers, vertical clips, title cards, captions, charts, CLI scaffold/render, 450-block registry components, media/audio/voiceover/color grading, rebuilding an existing video frame by frame, or sampling a proven episode style) to the exact sibling HyperFrames skill. Read this first for HyperFrames work, then load only the matched sibling SKILL.md on demand.
---

# HyperFrames Core Skill Router

> **Skill location.** Resolve the selected skill by ID in the active client. In a checkout of this repository, read `../../../../marketplaces/video/plugins/video/skills/<skill-name>/SKILL.md` relative to this file. Only load the relevant guides. If the skill is unavailable, tell the user which dependency is missing.

| Skill | Scope |
| :--- | :--- |
| `hyperframes` | **Core entry point.** Render contract, composition structure (`index.html`, `compositions/`, `assets/`), work loop, and requirements for every video type (launch films, explainers, music videos, charts, maps, vertical clips, title cards, captions, overlays). Read first for any new or edited video. |
| `hyperframes-cli` | CLI operations: scaffold (`init`), check frames, edit timelines, preview, render, share, project history, `--json` output, unattended pinning, and failure recovery. |
| `hyperframes-registry` | ~450 ready-made editable blocks & components (transitions, overlays, titles, kinetic type, captions, charts, map overlays, 3D, camera moves). Check before hand-building named visuals (`hyperframes add` / catalog). |
| `media-use` | Resolve, generate, and mix media for HyperFrames: music, SFX, images, icons, logos, voiceover, avatars, generated video, transcripts, cutouts, color grades/looks (HeyGen or free local tools), and audio mixing. |
| `reverse-any-video` | Rebuild an existing video file frame by frame as an editable HyperFrames project (motion graphics, talking heads, live action, or AI footage). Use to reverse, recreate, remake, replicate, or copy a specific video. |
| `style-sampling` | Produce a new episode in a proven video style (Collage Explainer, Finance Explainer, Animated Science Explainer, 3D Brand Explainer, 3D True Crime) on the user's topic. |

## Routing Rules

- **Making or editing any video:** Always load `hyperframes` first; add `hyperframes-cli`, `hyperframes-registry`, or `media-use` only as needed for the step.
- **Copying/rebuilding a single reference video:** Load `reverse-any-video` + `hyperframes`.
- **Creating a new episode in a channel/series style:** Load `style-sampling` + `hyperframes`.
- **Running CLI scripts:** Remember that `<SKILLS>` resolves to `../../../../marketplaces/video/plugins/video/skills` (so `node ../../../../marketplaces/video/plugins/video/skills/hyperframes/scripts/plugin-cli.mjs <command>`).
