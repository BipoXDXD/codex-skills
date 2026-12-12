---
name: mobbin-router
description: >
  Routes any Mobbin design-reference task (checking what Mobbin can/can't do, searching real app screens/flows/sections via Mobbin MCP, redesigning/improving/restyling a screen from real product references, or writing plain-language Mobbin reports) to the exact sibling Mobbin skill. Read this first before any Mobbin tool or design-reference task, then load only the matched sibling SKILL.md on demand.
---

# Mobbin Skill Router

Choose only the relevant skills below. Read the SKILL.md for each by ID in your client, or use the relative path `../<skill-name>/SKILL.md` from this directory. If the skill or the service it requires is unavailable, explain which dependency is missing before attempting the task.

<!-- Adapted for portable installation. Local paths were replaced with skill IDs and relative locations. -->

| Skill | Scope |
| :--- | :--- |
| `best-practices` | **Read first.** Explains what Mobbin can and can't do and how the Mobbin skills work together. Load before any other Mobbin skill or MCP tool when the user asks about Mobbin or starts a design task Mobbin could help with. |
| `search` | Query crafting, search modes, pagination, and fallbacks for Mobbin MCP. Load before every call to `search_screens`, `search_flows`, or `search_sections`. |
| `redesign-screen` | End-to-end workflow to redesign, improve, restyle, or rebuild a screen/section/component using real app patterns from Mobbin while staying in the user's design system (produces before/after + evidence report). |
| `plain-writing` | Editing pass for prose written by Mobbin skills (redesign reports, scoping options, design briefs, benchmarks) so it reads like a human designer wrote it. Only use inside Mobbin tasks. |

## Routing Rules

- **Starting any Mobbin task:** Load `best-practices` first.
- **Searching screens, flows, or sections:** Load `best-practices` + `search`.
- **Redesigning or exploring directions for a screen:** Load `best-practices` + `redesign-screen` (+ `search` for reference queries and `plain-writing` for the final report).
