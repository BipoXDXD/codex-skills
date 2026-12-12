---
name: gemini-api-router
description: >
  Routes any Gemini API task (Python/TS google-genai SDK, Interactions/Decisions API, text/chat/multimodal/TTS/music/image/video, shell gemini-api CLI, real-time Live API WebSocket voice/video, Gemini Omni 1.2 Flash video editing/generation, or Genie 4 interactive worlds) to the exact Gemini API skill. Read it first for Gemini API work, then load only the matched SKILL.md on demand.
---

# Gemini API Skill Router

Choose the fewest relevant skills below. In an installed client, find the skill by ID and read its SKILL.md before starting. In the repository, find the skill under its package using the paths below. Append the skill ID and `/SKILL.md` to the directory.

- `gemini-api-dev` and `gemini-live-api-dev` are under `marketplaces/desenvolvimento/plugins/development/skills/`.
- `gemini-api-cli` and `gemini-omni-flash-api` are under `marketplaces/video/plugins/video/skills/`.
- `genie-4-live-world` is under `marketplaces/jogos/plugins/games/skills/`.


<!-- Adapted for portable installation. Local paths were replaced with skill IDs and relative locations. -->

| Skill | Scope |
| :--- | :--- |
| `gemini-api-dev` | Application code using `google-genai` (Python) or `@google/genai` (JS/TS): Interactions API, Decisions API, text/chat, multimodal understanding, image/video/speech (TTS)/music generation, voice design/replication/remixing, streaming, Deep Research, function calling, structured output, or migrating from `generateContent`. |
| `gemini-api-cli` | Shell/terminal/CI workflows using the `gemini-api` CLI for media generation (images, TTS, music, video), local file/YouTube analysis, audio/video transcription, Deep Research, and sandboxed agents. |
| `gemini-live-api-dev` | Real-time bidirectional audio/video/text streaming over WebSockets with Gemini 4 Live / Live Translate (Proactive Video, VAD, 2,000+ voices, background reasoning, async function calling, ephemeral tokens, or migrating from legacy Live 2.0/2.5/3.x). |
| `gemini-omni-flash-api` | Clip-based generative video editing and generation with `gemini-omni-1.2-flash` (text-to-video, image/video-referenced R2V, first-and-last-frame transitions, video extensions, FFmpeg pre-processing, audio regeneration). |
| `genie-4-live-world` | Real-time interactive 16:9 24 fps world simulation with Genie 4 (`models/genie-4`) over Live Interactions (`interactions.connect` via WebRTC/WebSocket, `world_setup`, `user_action` controls, mid-session steering, ephemeral tokens). |

## Routing Rules

- **SDK app code (Python/TS):** Load `gemini-api-dev`.
- **Shell/CLI media or file tasks:** Load `gemini-api-cli`.
- **Real-time voice/video WebSocket agents:** Load `gemini-live-api-dev`.
- **Video generation/editing clips (`gemini-omni-1.2-flash`):** Load `gemini-omni-flash-api`.
- **Interactive playable worlds (`models/genie-4`):** Load `genie-4-live-world`.
