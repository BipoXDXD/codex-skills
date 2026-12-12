# Skills complementares

[Catálogo dos seis pacotes](CATALOGO.md) · [Guia de instalação](docs/INSTALACAO.md) · [Licença MIT](LICENSE) · [Origens e avisos de terceiros](ORIGENS.md)

Estas 274 skills estão organizadas por 32 fontes. O catálogo inclui guias de plugins externos, rotinas pessoais sem dados de conta e versões públicas de integrações. Cada nome abre o arquivo da skill neste repositório.

## Como obter

Escolha um comando e uma pasta nova. A exportação preserva a estrutura da fonte, os scripts de apoio e as licenças. Ao escolher apenas uma skill, as outras instruções do mesmo grupo ficam como `GUIDE.md`. O comando não executa scripts de terceiros, registra plugins ou modifica os perfis dos aplicativos.

| Seleção | Comando |
|---|---|
| Ver a lista | `npx github:BipoXDXD/codex-skills#main --extras --list` |
| Todos os complementos | `npx github:BipoXDXD/codex-skills#main --extras --all --dest ./extras` |
| Backend Design | `npx github:BipoXDXD/codex-skills#main --extras --package backend-design --dest ./backend` |
| Somente Migration Safety | `npx github:BipoXDXD/codex-skills#main --extras --skill migration-safety --dest ./migracoes` |

Use a pasta exportada como referência ou abra o arquivo `SKILL.md` indicado. Antes de ativar o conteúdo no cliente, verifique se o plugin de origem já fornece a mesma skill. Alguns guias exigem o aplicativo, a CLI ou o MCP do fornecedor. Os roteadores também usam os IDs do catálogo principal. Para preservar os caminhos entre os dois catálogos, use um checkout do repositório inteiro.

## Fontes

| Fonte | Skills | Exportar o grupo |
|---|---:|---|
| [AWS Core](#aws) | 29 | `npx github:BipoXDXD/codex-skills#main --extras --package aws --dest ./aws` |
| [Backend Design](#backend-design) | 13 | `npx github:BipoXDXD/codex-skills#main --extras --package backend-design --dest ./backend-design` |
| [Blender](#blender) | 32 | `npx github:BipoXDXD/codex-skills#main --extras --package blender --dest ./blender` |
| [Chrome DevTools](#chrome-devtools) | 8 | `npx github:BipoXDXD/codex-skills#main --extras --package chrome-devtools --dest ./chrome-devtools` |
| [Claude Code Setup](#claude-code-setup) | 1 | `npx github:BipoXDXD/codex-skills#main --extras --package claude-code-setup --dest ./claude-code-setup` |
| [Claude HUD](#claude-hud) | 1 | `npx github:BipoXDXD/codex-skills#main --extras --package claude-hud --dest ./claude-hud` |
| [Claude MD Management](#claude-md-management) | 1 | `npx github:BipoXDXD/codex-skills#main --extras --package claude-md-management --dest ./claude-md-management` |
| [Cloudflare](#cloudflare) | 26 | `npx github:BipoXDXD/codex-skills#main --extras --package cloudflare --dest ./cloudflare` |
| [DBHub](#dbhub) | 2 | `npx github:BipoXDXD/codex-skills#main --extras --package dbhub --dest ./dbhub` |
| [Anthropic Document Skills](#document-skills) | 3 | `npx github:BipoXDXD/codex-skills#main --extras --package document-skills --dest ./document-skills` |
| [ElevenLabs](#elevenlabs) | 42 | `npx github:BipoXDXD/codex-skills#main --extras --package elevenlabs --dest ./elevenlabs` |
| [Gemini API](#gemini-api) | 1 | `npx github:BipoXDXD/codex-skills#main --extras --package gemini-api --dest ./gemini-api` |
| [Google Drive](#google-drive) | 5 | `npx github:BipoXDXD/codex-skills#main --extras --package google-drive --dest ./google-drive` |
| [Higgsfield](#higgsfield) | 2 | `npx github:BipoXDXD/codex-skills#main --extras --package higgsfield --dest ./higgsfield` |
| [Hookify](#hookify) | 1 | `npx github:BipoXDXD/codex-skills#main --extras --package hookify --dest ./hookify` |
| [Hostinger](#hostinger) | 8 | `npx github:BipoXDXD/codex-skills#main --extras --package hostinger --dest ./hostinger` |
| [Matt Pocock](#mattpocock) | 40 | `npx github:BipoXDXD/codex-skills#main --extras --package mattpocock --dest ./mattpocock` |
| [MCP Server Development](#mcp-server-dev) | 3 | `npx github:BipoXDXD/codex-skills#main --extras --package mcp-server-dev --dest ./mcp-server-dev` |
| [Meshy](#meshy) | 2 | `npx github:BipoXDXD/codex-skills#main --extras --package meshy --dest ./meshy` |
| [Microsoft Docs](#microsoft-docs) | 4 | `npx github:BipoXDXD/codex-skills#main --extras --package microsoft-docs --dest ./microsoft-docs` |
| [Mobbin](#mobbin) | 5 | `npx github:BipoXDXD/codex-skills#main --extras --package mobbin --dest ./mobbin` |
| [Modern Web Guidance](#modern-web-guidance) | 1 | `npx github:BipoXDXD/codex-skills#main --extras --package modern-web-guidance --dest ./modern-web-guidance` |
| [OpenAI Skills](#openai-skills) | 6 | `npx github:BipoXDXD/codex-skills#main --extras --package openai-skills --dest ./openai-skills` |
| [Rotinas pessoais](#pessoais) | 2 | `npx github:BipoXDXD/codex-skills#main --extras --package pessoais --dest ./pessoais` |
| [Playground](#playground) | 1 | `npx github:BipoXDXD/codex-skills#main --extras --package playground --dest ./playground` |
| [Remotion Elements](#remotion-elements) | 1 | `npx github:BipoXDXD/codex-skills#main --extras --package remotion-elements --dest ./remotion-elements` |
| [Seleção de skills por tarefa](#roteadores) | 6 | `npx github:BipoXDXD/codex-skills#main --extras --package roteadores --dest ./roteadores` |
| [Session Report](#session-report) | 1 | `npx github:BipoXDXD/codex-skills#main --extras --package session-report --dest ./session-report` |
| [Slack](#slack) | 9 | `npx github:BipoXDXD/codex-skills#main --extras --package slack --dest ./slack` |
| [Superpowers](#superpowers) | 15 | `npx github:BipoXDXD/codex-skills#main --extras --package superpowers --dest ./superpowers` |
| [Taste Skill](#taste) | 1 | `npx github:BipoXDXD/codex-skills#main --extras --package taste --dest ./taste` |
| [Workflow Audit](#workflow-audit) | 2 | `npx github:BipoXDXD/codex-skills#main --extras --package workflow-audit --dest ./workflow-audit` |

## aws

**AWS Core** · [Pasta](complementos/aws/) · [Origem](https://github.com/aws/agent-toolkit-for-aws) · [Avisos](complementos/aws/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`amazon-bedrock`](complementos/aws/skills/amazon-bedrock/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill amazon-bedrock --dest ./amazon-bedrock` |
| [`aws-ai-ml`](complementos/aws/skills/aws-ai-ml/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-ai-ml --dest ./aws-ai-ml` |
| [`aws-amplify`](complementos/aws/skills/aws-amplify/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-amplify --dest ./aws-amplify` |
| [`aws-app-monetization`](complementos/aws/skills/aws-app-monetization/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-app-monetization --dest ./aws-app-monetization` |
| [`aws-auth`](complementos/aws/skills/aws-auth/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-auth --dest ./aws-auth` |
| [`aws-billing-and-cost-management`](complementos/aws/skills/aws-billing-and-cost-management/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-billing-and-cost-management --dest ./aws-billing-and-cost-management` |
| [`aws-cdk`](complementos/aws/skills/aws-cdk/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-cdk --dest ./aws-cdk` |
| [`aws-cdk-blocks`](complementos/aws/skills/aws-cdk-blocks/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-cdk-blocks --dest ./aws-cdk-blocks` |
| [`aws-cloudformation`](complementos/aws/skills/aws-cloudformation/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-cloudformation --dest ./aws-cloudformation` |
| [`aws-compute`](complementos/aws/skills/aws-compute/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-compute --dest ./aws-compute` |
| [`aws-containers`](complementos/aws/skills/aws-containers/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-containers --dest ./aws-containers` |
| [`aws-database`](complementos/aws/skills/aws-database/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-database --dest ./aws-database` |
| [`aws-deployment`](complementos/aws/skills/aws-deployment/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-deployment --dest ./aws-deployment` |
| [`aws-emulator`](complementos/aws/skills/aws-emulator/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-emulator --dest ./aws-emulator` |
| [`aws-iam`](complementos/aws/skills/aws-iam/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-iam --dest ./aws-iam` |
| [`aws-investigation`](complementos/aws/skills/aws-investigation/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-investigation --dest ./aws-investigation` |
| [`aws-messaging-and-streaming`](complementos/aws/skills/aws-messaging-and-streaming/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-messaging-and-streaming --dest ./aws-messaging-and-streaming` |
| [`aws-networking`](complementos/aws/skills/aws-networking/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-networking --dest ./aws-networking` |
| [`aws-observability`](complementos/aws/skills/aws-observability/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-observability --dest ./aws-observability` |
| [`aws-sdk-js-v3-usage`](complementos/aws/skills/aws-sdk-js-v3-usage/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-sdk-js-v3-usage --dest ./aws-sdk-js-v3-usage` |
| [`aws-sdk-python-usage`](complementos/aws/skills/aws-sdk-python-usage/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-sdk-python-usage --dest ./aws-sdk-python-usage` |
| [`aws-sdk-swift-usage`](complementos/aws/skills/aws-sdk-swift-usage/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-sdk-swift-usage --dest ./aws-sdk-swift-usage` |
| [`aws-secrets-manager`](complementos/aws/skills/aws-secrets-manager/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-secrets-manager --dest ./aws-secrets-manager` |
| [`aws-security`](complementos/aws/skills/aws-security/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-security --dest ./aws-security` |
| [`aws-serverless`](complementos/aws/skills/aws-serverless/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-serverless --dest ./aws-serverless` |
| [`aws-storage`](complementos/aws/skills/aws-storage/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-storage --dest ./aws-storage` |
| [`aws-well-architected-review`](complementos/aws/skills/aws-well-architected-review/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill aws-well-architected-review --dest ./aws-well-architected-review` |
| [`launch-with-aws`](complementos/aws/skills/launch-with-aws/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill launch-with-aws --dest ./launch-with-aws` |
| [`signing-in-to-aws`](complementos/aws/skills/signing-in-to-aws/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill signing-in-to-aws --dest ./signing-in-to-aws` |

## backend-design

**Backend Design** · [Pasta](complementos/backend-design/) · [Origem](https://github.com/sheitabrk/backend-design) · [Avisos](complementos/backend-design/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`auth-and-authorization`](complementos/backend-design/skills/auth-and-authorization/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill auth-and-authorization --dest ./auth-and-authorization` |
| [`boring-by-default`](complementos/backend-design/skills/boring-by-default/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill boring-by-default --dest ./boring-by-default` |
| [`data-modeling-discipline`](complementos/backend-design/skills/data-modeling-discipline/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill data-modeling-discipline --dest ./data-modeling-discipline` |
| [`debugging-discipline`](complementos/backend-design/skills/debugging-discipline/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill debugging-discipline --dest ./debugging-discipline` |
| [`error-handling-as-design`](complementos/backend-design/skills/error-handling-as-design/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill error-handling-as-design --dest ./error-handling-as-design` |
| [`idempotency-and-side-effects`](complementos/backend-design/skills/idempotency-and-side-effects/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill idempotency-and-side-effects --dest ./idempotency-and-side-effects` |
| [`migration-safety`](complementos/backend-design/skills/migration-safety/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill migration-safety --dest ./migration-safety` |
| [`observability-by-default`](complementos/backend-design/skills/observability-by-default/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill observability-by-default --dest ./observability-by-default` |
| [`performance-and-scaling`](complementos/backend-design/skills/performance-and-scaling/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill performance-and-scaling --dest ./performance-and-scaling` |
| [`query-discipline`](complementos/backend-design/skills/query-discipline/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill query-discipline --dest ./query-discipline` |
| [`security-discipline`](complementos/backend-design/skills/security-discipline/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill security-discipline --dest ./security-discipline` |
| [`testing-with-discernment`](complementos/backend-design/skills/testing-with-discernment/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill testing-with-discernment --dest ./testing-with-discernment` |
| [`think-before-coding`](complementos/backend-design/skills/think-before-coding/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill think-before-coding --dest ./think-before-coding` |

## blender

**Blender** · [Pasta](complementos/blender/) · [Origem](https://github.com/EL4CTEO/blender-skills) · [Avisos](complementos/blender/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`blender-addon-development`](complementos/blender/skills/blender-addon-development/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-addon-development --dest ./blender-addon-development` |
| [`blender-animation`](complementos/blender/skills/blender-animation/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-animation --dest ./blender-animation` |
| [`blender-asset-qa`](complementos/blender/skills/blender-asset-qa/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-asset-qa --dest ./blender-asset-qa` |
| [`blender-camera-framing`](complementos/blender/skills/blender-camera-framing/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-camera-framing --dest ./blender-camera-framing` |
| [`blender-character-rigging`](complementos/blender/skills/blender-character-rigging/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-character-rigging --dest ./blender-character-rigging` |
| [`blender-clothing`](complementos/blender/skills/blender-clothing/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-clothing --dest ./blender-clothing` |
| [`blender-compositing`](complementos/blender/skills/blender-compositing/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-compositing --dest ./blender-compositing` |
| [`blender-core`](complementos/blender/skills/blender-core/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-core --dest ./blender-core` |
| [`blender-environment-kits`](complementos/blender/skills/blender-environment-kits/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-environment-kits --dest ./blender-environment-kits` |
| [`blender-export-pipelines`](complementos/blender/skills/blender-export-pipelines/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-export-pipelines --dest ./blender-export-pipelines` |
| [`blender-facial-shapekeys`](complementos/blender/skills/blender-facial-shapekeys/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-facial-shapekeys --dest ./blender-facial-shapekeys` |
| [`blender-game-optimization`](complementos/blender/skills/blender-game-optimization/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-game-optimization --dest ./blender-game-optimization` |
| [`blender-gaussian-splats`](complementos/blender/skills/blender-gaussian-splats/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-gaussian-splats --dest ./blender-gaussian-splats` |
| [`blender-geometry-nodes`](complementos/blender/skills/blender-geometry-nodes/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-geometry-nodes --dest ./blender-geometry-nodes` |
| [`blender-hair-grooming`](complementos/blender/skills/blender-hair-grooming/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-hair-grooming --dest ./blender-hair-grooming` |
| [`blender-hardsurface-modeling`](complementos/blender/skills/blender-hardsurface-modeling/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-hardsurface-modeling --dest ./blender-hardsurface-modeling` |
| [`blender-interchange-qa`](complementos/blender/skills/blender-interchange-qa/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-interchange-qa --dest ./blender-interchange-qa` |
| [`blender-lighting-lookdev`](complementos/blender/skills/blender-lighting-lookdev/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-lighting-lookdev --dest ./blender-lighting-lookdev` |
| [`blender-pbr-materials`](complementos/blender/skills/blender-pbr-materials/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-pbr-materials --dest ./blender-pbr-materials` |
| [`blender-pipeline-automation`](complementos/blender/skills/blender-pipeline-automation/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-pipeline-automation --dest ./blender-pipeline-automation` |
| [`blender-rendering`](complementos/blender/skills/blender-rendering/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-rendering --dest ./blender-rendering` |
| [`blender-retopology-uv`](complementos/blender/skills/blender-retopology-uv/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-retopology-uv --dest ./blender-retopology-uv` |
| [`blender-scene-setup`](complementos/blender/skills/blender-scene-setup/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-scene-setup --dest ./blender-scene-setup` |
| [`blender-sculpting`](complementos/blender/skills/blender-sculpting/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-sculpting --dest ./blender-sculpting` |
| [`blender-simulation`](complementos/blender/skills/blender-simulation/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-simulation --dest ./blender-simulation` |
| [`blender-stylized-npr`](complementos/blender/skills/blender-stylized-npr/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-stylized-npr --dest ./blender-stylized-npr` |
| [`blender-texture-baking`](complementos/blender/skills/blender-texture-baking/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-texture-baking --dest ./blender-texture-baking` |
| [`blender-texturing`](complementos/blender/skills/blender-texturing/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-texturing --dest ./blender-texturing` |
| [`blender-time-of-day`](complementos/blender/skills/blender-time-of-day/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-time-of-day --dest ./blender-time-of-day` |
| [`blender-video-editing`](complementos/blender/skills/blender-video-editing/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-video-editing --dest ./blender-video-editing` |
| [`blender-weather-fx`](complementos/blender/skills/blender-weather-fx/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-weather-fx --dest ./blender-weather-fx` |
| [`blender-workflow-recipes`](complementos/blender/skills/blender-workflow-recipes/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-workflow-recipes --dest ./blender-workflow-recipes` |

## chrome-devtools

**Chrome DevTools** · [Pasta](complementos/chrome-devtools/) · [Origem](https://github.com/ChromeDevTools/chrome-devtools-mcp) · [Avisos](complementos/chrome-devtools/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`a11y-debugging`](complementos/chrome-devtools/skills/a11y-debugging/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill a11y-debugging --dest ./a11y-debugging` |
| [`chrome-devtools`](complementos/chrome-devtools/skills/chrome-devtools/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill chrome-devtools --dest ./chrome-devtools` |
| [`chrome-devtools-cli`](complementos/chrome-devtools/skills/chrome-devtools-cli/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill chrome-devtools-cli --dest ./chrome-devtools-cli` |
| [`cookie-debugging`](complementos/chrome-devtools/skills/cookie-debugging/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill cookie-debugging --dest ./cookie-debugging` |
| [`debug-optimize-lcp`](complementos/chrome-devtools/skills/debug-optimize-lcp/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill debug-optimize-lcp --dest ./debug-optimize-lcp` |
| [`inspect-in-devtools`](complementos/chrome-devtools/skills/inspect-in-devtools/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill inspect-in-devtools --dest ./inspect-in-devtools` |
| [`memory-leak-debugging`](complementos/chrome-devtools/skills/memory-leak-debugging/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill memory-leak-debugging --dest ./memory-leak-debugging` |
| [`troubleshooting`](complementos/chrome-devtools/skills/troubleshooting/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill troubleshooting --dest ./troubleshooting` |

## claude-code-setup

**Claude Code Setup** · [Pasta](complementos/claude-code-setup/) · [Origem](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-code-setup) · [Avisos](complementos/claude-code-setup/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`claude-automation-recommender`](complementos/claude-code-setup/skills/claude-automation-recommender/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill claude-automation-recommender --dest ./claude-automation-recommender` |

## claude-hud

**Claude HUD** · [Pasta](complementos/claude-hud/) · [Origem](https://github.com/jarrodwatts/claude-hud) · [Avisos](complementos/claude-hud/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`hud`](complementos/claude-hud/skills/hud/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill hud --dest ./hud` |

## claude-md-management

**Claude MD Management** · [Pasta](complementos/claude-md-management/) · [Origem](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-md-management) · [Avisos](complementos/claude-md-management/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`claude-md-improver`](complementos/claude-md-management/skills/claude-md-improver/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill claude-md-improver --dest ./claude-md-improver` |

## cloudflare

**Cloudflare** · [Pasta](complementos/cloudflare/) · [Origem](https://github.com/cloudflare/skills) · [Avisos](complementos/cloudflare/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`agents-sdk`](complementos/cloudflare/skills/agents-sdk/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill agents-sdk --dest ./agents-sdk` |
| [`artifacts`](complementos/cloudflare/skills/artifacts/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill artifacts --dest ./artifacts` |
| [`basin`](complementos/cloudflare/skills/basin/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill basin --dest ./basin` |
| [`cf-cli`](complementos/cloudflare/skills/cf-cli/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill cf-cli --dest ./cf-cli` |
| [`cloudflare`](complementos/cloudflare/skills/cloudflare/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill cloudflare --dest ./cloudflare` |
| [`cloudflare-app-bootstrap`](complementos/cloudflare/skills/cloudflare-app-bootstrap/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill cloudflare-app-bootstrap --dest ./cloudflare-app-bootstrap` |
| [`cloudflare-email-service`](complementos/cloudflare/skills/cloudflare-email-service/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill cloudflare-email-service --dest ./cloudflare-email-service` |
| [`cloudflare-one`](complementos/cloudflare/skills/cloudflare-one/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill cloudflare-one --dest ./cloudflare-one` |
| [`cloudflare-one-migrations`](complementos/cloudflare/skills/cloudflare-one-migrations/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill cloudflare-one-migrations --dest ./cloudflare-one-migrations` |
| [`cloudflare-router`](complementos/cloudflare/skills/cloudflare-router/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill cloudflare-router --dest ./cloudflare-router` |
| [`durable-objects`](complementos/cloudflare/skills/durable-objects/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill durable-objects --dest ./durable-objects` |
| [`flagship`](complementos/cloudflare/skills/flagship/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill flagship --dest ./flagship` |
| [`frameworks-on-cloudflare`](complementos/cloudflare/skills/frameworks-on-cloudflare/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill frameworks-on-cloudflare --dest ./frameworks-on-cloudflare` |
| [`gateway-workers`](complementos/cloudflare/skills/gateway-workers/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill gateway-workers --dest ./gateway-workers` |
| [`k2`](complementos/cloudflare/skills/k2/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill k2 --dest ./k2` |
| [`nextjs-on-cloudflare`](complementos/cloudflare/skills/nextjs-on-cloudflare/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill nextjs-on-cloudflare --dest ./nextjs-on-cloudflare` |
| [`programmable-flow-protection`](complementos/cloudflare/skills/programmable-flow-protection/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill programmable-flow-protection --dest ./programmable-flow-protection` |
| [`sandbox-migrate-to-next`](complementos/cloudflare/skills/sandbox-migrate-to-next/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill sandbox-migrate-to-next --dest ./sandbox-migrate-to-next` |
| [`sandbox-next`](complementos/cloudflare/skills/sandbox-next/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill sandbox-next --dest ./sandbox-next` |
| [`sandbox-stable`](complementos/cloudflare/skills/sandbox-stable/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill sandbox-stable --dest ./sandbox-stable` |
| [`turnstile-spin`](complementos/cloudflare/skills/turnstile-spin/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill turnstile-spin --dest ./turnstile-spin` |
| [`web-perf`](complementos/cloudflare/skills/web-perf/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill web-perf --dest ./web-perf` |
| [`workers-best-practices`](complementos/cloudflare/skills/workers-best-practices/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill workers-best-practices --dest ./workers-best-practices` |
| [`workers-development`](complementos/cloudflare/skills/workers-development/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill workers-development --dest ./workers-development` |
| [`workers-profiling`](complementos/cloudflare/skills/workers-profiling/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill workers-profiling --dest ./workers-profiling` |
| [`wrangler`](complementos/cloudflare/skills/wrangler/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill wrangler --dest ./wrangler` |

## dbhub

**DBHub** · [Pasta](complementos/dbhub/) · [Origem](https://github.com/bytebase/dbhub) · [Avisos](complementos/dbhub/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`explore`](complementos/dbhub/skills/explore/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill explore --dest ./explore` |
| [`setup`](complementos/dbhub/skills/setup/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill setup --dest ./setup` |

## document-skills

**Anthropic Document Skills** · [Pasta](complementos/document-skills/) · [Origem](https://github.com/anthropics/skills/tree/main/skills) · [Avisos](complementos/document-skills/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`docx`](complementos/document-skills/skills/docx/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill docx --dest ./docx` |
| [`pptx`](complementos/document-skills/skills/pptx/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill pptx --dest ./pptx` |
| [`xlsx`](complementos/document-skills/skills/xlsx/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill xlsx --dest ./xlsx` |

## elevenlabs

**ElevenLabs** · [Pasta](complementos/elevenlabs/) · [Origem](https://github.com/elevenlabs/skills) · [Avisos](complementos/elevenlabs/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`agent-simplification`](complementos/elevenlabs/skills/agent-simplification/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill agent-simplification --dest ./agent-simplification` |
| [`agents`](complementos/elevenlabs/skills/agents/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill agents --dest ./agents` |
| [`agents-platform`](complementos/elevenlabs/skills/agents-platform/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill agents-platform --dest ./agents-platform` |
| [`architect-agent-memory`](complementos/elevenlabs/skills/architect-agent-memory/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-agent-memory --dest ./architect-agent-memory` |
| [`architect-branches-versions-merge`](complementos/elevenlabs/skills/architect-branches-versions-merge/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-branches-versions-merge --dest ./architect-branches-versions-merge` |
| [`architect-create-client-tool`](complementos/elevenlabs/skills/architect-create-client-tool/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-create-client-tool --dest ./architect-create-client-tool` |
| [`architect-create-llm-test`](complementos/elevenlabs/skills/architect-create-llm-test/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-create-llm-test --dest ./architect-create-llm-test` |
| [`architect-create-simulation-test`](complementos/elevenlabs/skills/architect-create-simulation-test/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-create-simulation-test --dest ./architect-create-simulation-test` |
| [`architect-create-tool-test`](complementos/elevenlabs/skills/architect-create-tool-test/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-create-tool-test --dest ./architect-create-tool-test` |
| [`architect-create-webhook-tool`](complementos/elevenlabs/skills/architect-create-webhook-tool/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-create-webhook-tool --dest ./architect-create-webhook-tool` |
| [`architect-edit-existing-tool`](complementos/elevenlabs/skills/architect-edit-existing-tool/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-edit-existing-tool --dest ./architect-edit-existing-tool` |
| [`architect-edit-string-fields`](complementos/elevenlabs/skills/architect-edit-string-fields/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-edit-string-fields --dest ./architect-edit-string-fields` |
| [`architect-edit-workflows`](complementos/elevenlabs/skills/architect-edit-workflows/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-edit-workflows --dest ./architect-edit-workflows` |
| [`architect-explain-test-runs`](complementos/elevenlabs/skills/architect-explain-test-runs/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-explain-test-runs --dest ./architect-explain-test-runs` |
| [`architect-explore-agent`](complementos/elevenlabs/skills/architect-explore-agent/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-explore-agent --dest ./architect-explore-agent` |
| [`architect-generate-agent`](complementos/elevenlabs/skills/architect-generate-agent/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-generate-agent --dest ./architect-generate-agent` |
| [`architect-get-agent-ci-green`](complementos/elevenlabs/skills/architect-get-agent-ci-green/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-get-agent-ci-green --dest ./architect-get-agent-ci-green` |
| [`architect-llm-selection`](complementos/elevenlabs/skills/architect-llm-selection/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-llm-selection --dest ./architect-llm-selection` |
| [`architect-manage-procedures`](complementos/elevenlabs/skills/architect-manage-procedures/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-manage-procedures --dest ./architect-manage-procedures` |
| [`architect-migrate-from-competitor`](complementos/elevenlabs/skills/architect-migrate-from-competitor/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-migrate-from-competitor --dest ./architect-migrate-from-competitor` |
| [`architect-migrate-to-procedures`](complementos/elevenlabs/skills/architect-migrate-to-procedures/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-migrate-to-procedures --dest ./architect-migrate-to-procedures` |
| [`architect-mock-all-tools`](complementos/elevenlabs/skills/architect-mock-all-tools/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-mock-all-tools --dest ./architect-mock-all-tools` |
| [`architect-post-call-data`](complementos/elevenlabs/skills/architect-post-call-data/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-post-call-data --dest ./architect-post-call-data` |
| [`architect-review-live-calls`](complementos/elevenlabs/skills/architect-review-live-calls/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-review-live-calls --dest ./architect-review-live-calls` |
| [`architect-schedule-launch`](complementos/elevenlabs/skills/architect-schedule-launch/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-schedule-launch --dest ./architect-schedule-launch` |
| [`architect-secure-for-production`](complementos/elevenlabs/skills/architect-secure-for-production/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-secure-for-production --dest ./architect-secure-for-production` |
| [`architect-structured-procedures`](complementos/elevenlabs/skills/architect-structured-procedures/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-structured-procedures --dest ./architect-structured-procedures` |
| [`architect-troubleshoot-tool-errors`](complementos/elevenlabs/skills/architect-troubleshoot-tool-errors/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-troubleshoot-tool-errors --dest ./architect-troubleshoot-tool-errors` |
| [`architect-turn-taking-latency`](complementos/elevenlabs/skills/architect-turn-taking-latency/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-turn-taking-latency --dest ./architect-turn-taking-latency` |
| [`architect-update-config-safely`](complementos/elevenlabs/skills/architect-update-config-safely/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill architect-update-config-safely --dest ./architect-update-config-safely` |
| [`code-tools`](complementos/elevenlabs/skills/code-tools/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill code-tools --dest ./code-tools` |
| [`creative-studio`](complementos/elevenlabs/skills/creative-studio/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill creative-studio --dest ./creative-studio` |
| [`dubbing`](complementos/elevenlabs/skills/dubbing/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill dubbing --dest ./dubbing` |
| [`fix-agent-qa-ticket`](complementos/elevenlabs/skills/fix-agent-qa-ticket/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill fix-agent-qa-ticket --dest ./fix-agent-qa-ticket` |
| [`music`](complementos/elevenlabs/skills/music/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill music --dest ./music` |
| [`setup-api-key`](complementos/elevenlabs/skills/setup-api-key/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill setup-api-key --dest ./setup-api-key` |
| [`sound-effects`](complementos/elevenlabs/skills/sound-effects/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill sound-effects --dest ./sound-effects` |
| [`speech-engine`](complementos/elevenlabs/skills/speech-engine/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill speech-engine --dest ./speech-engine` |
| [`speech-to-text`](complementos/elevenlabs/skills/speech-to-text/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill speech-to-text --dest ./speech-to-text` |
| [`text-to-speech`](complementos/elevenlabs/skills/text-to-speech/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill text-to-speech --dest ./text-to-speech` |
| [`voice-changer`](complementos/elevenlabs/skills/voice-changer/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill voice-changer --dest ./voice-changer` |
| [`voice-isolator`](complementos/elevenlabs/skills/voice-isolator/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill voice-isolator --dest ./voice-isolator` |

## gemini-api

**Gemini API** · [Pasta](complementos/gemini-api/) · [Origem](https://github.com/google-gemini/gemini-skills) · [Avisos](complementos/gemini-api/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`gemini-api-router`](complementos/gemini-api/skills/gemini-api-router/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill gemini-api-router --dest ./gemini-api-router` |

## google-drive

**Google Drive** · [Pasta](complementos/google-drive/) · [Origem](https://github.com/openai/plugins/tree/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/plugins/google-drive) · [Avisos](complementos/google-drive/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`google-docs`](complementos/google-drive/skills/google-docs/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill google-docs --dest ./google-docs` |
| [`google-drive`](complementos/google-drive/skills/google-drive/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill google-drive --dest ./google-drive` |
| [`google-drive-comments`](complementos/google-drive/skills/google-drive-comments/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill google-drive-comments --dest ./google-drive-comments` |
| [`google-sheets`](complementos/google-drive/skills/google-sheets/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill google-sheets --dest ./google-sheets` |
| [`google-slides`](complementos/google-drive/skills/google-slides/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill google-slides --dest ./google-slides` |

## higgsfield

**Higgsfield** · [Pasta](complementos/higgsfield/) · [Origem](https://github.com/higgsfield-ai/skills) · [Avisos](complementos/higgsfield/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`higgsfield-generate`](complementos/higgsfield/skills/higgsfield-generate/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill higgsfield-generate --dest ./higgsfield-generate` |
| [`higgsfield-websites`](complementos/higgsfield/skills/higgsfield-websites/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill higgsfield-websites --dest ./higgsfield-websites` |

## hookify

**Hookify** · [Pasta](complementos/hookify/) · [Origem](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/hookify) · [Avisos](complementos/hookify/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`writing-hookify-rules`](complementos/hookify/skills/writing-rules/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill writing-hookify-rules --dest ./writing-hookify-rules` |

## hostinger

**Hostinger** · [Pasta](complementos/hostinger/) · [Origem](https://github.com/hostinger/mcp) · [Avisos](complementos/hostinger/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`audit-hosting`](complementos/hostinger/skills/audit-hosting/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill audit-hosting --dest ./audit-hosting` |
| [`connect-domain`](complementos/hostinger/skills/connect-domain/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill connect-domain --dest ./connect-domain` |
| [`deploy-to-hosting`](complementos/hostinger/skills/deploy-to-hosting/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill deploy-to-hosting --dest ./deploy-to-hosting` |
| [`hostinger-connect`](complementos/hostinger/skills/hostinger-connect/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill hostinger-connect --dest ./hostinger-connect` |
| [`hostinger-headless`](complementos/hostinger/skills/hostinger-headless/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill hostinger-headless --dest ./hostinger-headless` |
| [`maintain-wordpress`](complementos/hostinger/skills/maintain-wordpress/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill maintain-wordpress --dest ./maintain-wordpress` |
| [`migrate-to-hosting`](complementos/hostinger/skills/migrate-to-hosting/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill migrate-to-hosting --dest ./migrate-to-hosting` |
| [`troubleshoot-website`](complementos/hostinger/skills/troubleshoot-website/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill troubleshoot-website --dest ./troubleshoot-website` |

## mattpocock

**Matt Pocock** · [Pasta](complementos/mattpocock/) · [Origem](https://github.com/mattpocock/skills) · [Avisos](complementos/mattpocock/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`ask-matt`](complementos/mattpocock/skills/engineering/ask-matt/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill ask-matt --dest ./ask-matt` |
| [`chief-of-staff`](complementos/mattpocock/skills/in-progress/chief-of-staff/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill chief-of-staff --dest ./chief-of-staff` |
| [`claude-handoff`](complementos/mattpocock/skills/in-progress/claude-handoff/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill claude-handoff --dest ./claude-handoff` |
| [`code-review`](complementos/mattpocock/skills/engineering/code-review/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill code-review --dest ./code-review` |
| [`codebase-design`](complementos/mattpocock/skills/engineering/codebase-design/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill codebase-design --dest ./codebase-design` |
| [`diagnosing-bugs`](complementos/mattpocock/skills/engineering/diagnosing-bugs/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill diagnosing-bugs --dest ./diagnosing-bugs` |
| [`domain-modeling`](complementos/mattpocock/skills/engineering/domain-modeling/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill domain-modeling --dest ./domain-modeling` |
| [`git-guardrails-claude-code`](complementos/mattpocock/skills/misc/git-guardrails-claude-code/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill git-guardrails-claude-code --dest ./git-guardrails-claude-code` |
| [`grill-me`](complementos/mattpocock/skills/productivity/grill-me/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill grill-me --dest ./grill-me` |
| [`grill-with-docs`](complementos/mattpocock/skills/engineering/grill-with-docs/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill grill-with-docs --dest ./grill-with-docs` |
| [`grilling`](complementos/mattpocock/skills/productivity/grilling/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill grilling --dest ./grilling` |
| [`handoff`](complementos/mattpocock/skills/productivity/handoff/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill handoff --dest ./handoff` |
| [`implement`](complementos/mattpocock/skills/engineering/implement/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill implement --dest ./implement` |
| [`implement-spec`](complementos/mattpocock/skills/engineering/implement-spec/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill implement-spec --dest ./implement-spec` |
| [`improve-codebase-architecture`](complementos/mattpocock/skills/engineering/improve-codebase-architecture/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill improve-codebase-architecture --dest ./improve-codebase-architecture` |
| [`loop-me`](complementos/mattpocock/skills/in-progress/loop-me/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill loop-me --dest ./loop-me` |
| [`migrate-to-shoehorn`](complementos/mattpocock/skills/misc/migrate-to-shoehorn/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill migrate-to-shoehorn --dest ./migrate-to-shoehorn` |
| [`perfect-docs`](complementos/mattpocock/skills/in-progress/perfect-docs/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill perfect-docs --dest ./perfect-docs` |
| [`pr`](complementos/mattpocock/skills/engineering/pr/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill pr --dest ./pr` |
| [`prototype`](complementos/mattpocock/skills/engineering/prototype/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill prototype --dest ./prototype` |
| [`research`](complementos/mattpocock/skills/engineering/research/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill research --dest ./research` |
| [`retro`](complementos/mattpocock/skills/engineering/retro/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill retro --dest ./retro` |
| [`scaffold-exercises`](complementos/mattpocock/skills/misc/scaffold-exercises/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill scaffold-exercises --dest ./scaffold-exercises` |
| [`setup-matt-pocock-skills`](complementos/mattpocock/skills/engineering/setup-matt-pocock-skills/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill setup-matt-pocock-skills --dest ./setup-matt-pocock-skills` |
| [`setup-pre-commit`](complementos/mattpocock/skills/misc/setup-pre-commit/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill setup-pre-commit --dest ./setup-pre-commit` |
| [`setup-ts-deep-modules`](complementos/mattpocock/skills/in-progress/setup-ts-deep-modules/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill setup-ts-deep-modules --dest ./setup-ts-deep-modules` |
| [`software-factory`](complementos/mattpocock/skills/in-progress/software-factory/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill software-factory --dest ./software-factory` |
| [`tdd`](complementos/mattpocock/skills/engineering/tdd/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill tdd --dest ./tdd` |
| [`teach`](complementos/mattpocock/skills/productivity/teach/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill teach --dest ./teach` |
| [`to-questionnaire`](complementos/mattpocock/skills/productivity/to-questionnaire/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill to-questionnaire --dest ./to-questionnaire` |
| [`to-spec`](complementos/mattpocock/skills/engineering/to-spec/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill to-spec --dest ./to-spec` |
| [`to-tickets`](complementos/mattpocock/skills/engineering/to-tickets/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill to-tickets --dest ./to-tickets` |
| [`triage`](complementos/mattpocock/skills/engineering/triage/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill triage --dest ./triage` |
| [`wait-what`](complementos/mattpocock/skills/productivity/wait-what/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill wait-what --dest ./wait-what` |
| [`wayfinder`](complementos/mattpocock/skills/engineering/wayfinder/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill wayfinder --dest ./wayfinder` |
| [`wizard`](complementos/mattpocock/skills/engineering/wizard/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill wizard --dest ./wizard` |
| [`writing-beats`](complementos/mattpocock/skills/in-progress/writing-beats/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill writing-beats --dest ./writing-beats` |
| [`writing-for-agents`](complementos/mattpocock/skills/productivity/writing-for-agents/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill writing-for-agents --dest ./writing-for-agents` |
| [`writing-fragments`](complementos/mattpocock/skills/in-progress/writing-fragments/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill writing-fragments --dest ./writing-fragments` |
| [`writing-shape`](complementos/mattpocock/skills/in-progress/writing-shape/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill writing-shape --dest ./writing-shape` |

## mcp-server-dev

**MCP Server Development** · [Pasta](complementos/mcp-server-dev/) · [Origem](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/mcp-server-dev) · [Avisos](complementos/mcp-server-dev/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`build-mcp-app`](complementos/mcp-server-dev/skills/build-mcp-app/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill build-mcp-app --dest ./build-mcp-app` |
| [`build-mcp-server`](complementos/mcp-server-dev/skills/build-mcp-server/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill build-mcp-server --dest ./build-mcp-server` |
| [`build-mcpb`](complementos/mcp-server-dev/skills/build-mcpb/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill build-mcpb --dest ./build-mcpb` |

## meshy

**Meshy** · [Pasta](complementos/meshy/) · [Origem](https://github.com/meshy-dev/meshy-3d-agent) · [Avisos](complementos/meshy/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`meshy-3d-generation`](complementos/meshy/skills/meshy-3d-generation/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill meshy-3d-generation --dest ./meshy-3d-generation` |
| [`meshy-3d-printing`](complementos/meshy/skills/meshy-3d-printing/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill meshy-3d-printing --dest ./meshy-3d-printing` |

## microsoft-docs

**Microsoft Docs** · [Pasta](complementos/microsoft-docs/) · [Origem](https://github.com/microsoftdocs/mcp) · [Avisos](complementos/microsoft-docs/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`microsoft-code-reference`](complementos/microsoft-docs/skills/microsoft-code-reference/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill microsoft-code-reference --dest ./microsoft-code-reference` |
| [`microsoft-docs`](complementos/microsoft-docs/skills/microsoft-docs/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill microsoft-docs --dest ./microsoft-docs` |
| [`microsoft-learn-cli`](complementos/microsoft-docs/cli/assets/microsoft-learn-cli/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill microsoft-learn-cli --dest ./microsoft-learn-cli` |
| [`microsoft-skill-creator`](complementos/microsoft-docs/skills/microsoft-skill-creator/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill microsoft-skill-creator --dest ./microsoft-skill-creator` |

## mobbin

**Mobbin** · [Pasta](complementos/mobbin/) · [Origem](https://github.com/mobbin/skills) · [Avisos](complementos/mobbin/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`best-practices`](complementos/mobbin/skills/best-practices/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill best-practices --dest ./best-practices` |
| [`mobbin-router`](complementos/mobbin/skills/mobbin-router/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill mobbin-router --dest ./mobbin-router` |
| [`plain-writing`](complementos/mobbin/skills/plain-writing/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill plain-writing --dest ./plain-writing` |
| [`redesign-screen`](complementos/mobbin/skills/redesign-screen/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill redesign-screen --dest ./redesign-screen` |
| [`search`](complementos/mobbin/skills/search/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill search --dest ./search` |

## modern-web-guidance

**Modern Web Guidance** · [Pasta](complementos/modern-web-guidance/) · [Origem](https://github.com/GoogleChrome/modern-web-guidance) · [Avisos](complementos/modern-web-guidance/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`modern-web-guidance`](complementos/modern-web-guidance/skills/modern-web-guidance/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill modern-web-guidance --dest ./modern-web-guidance` |

## openai-skills

**OpenAI Skills** · [Pasta](complementos/openai-skills/) · [Origem](https://github.com/openai/skills) · [Avisos](complementos/openai-skills/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`imagegen`](complementos/openai-skills/skills/imagegen/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill imagegen --dest ./imagegen` |
| [`openai-docs`](complementos/openai-skills/skills/openai-docs/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill openai-docs --dest ./openai-docs` |
| [`pdf`](complementos/openai-skills/skills/pdf/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill pdf --dest ./pdf` |
| [`plugin-creator`](complementos/openai-skills/skills/plugin-creator/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill plugin-creator --dest ./plugin-creator` |
| [`skill-creator`](complementos/openai-skills/skills/skill-creator/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill skill-creator --dest ./skill-creator` |
| [`skill-installer`](complementos/openai-skills/skills/skill-installer/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill skill-installer --dest ./skill-installer` |

## pessoais

**Rotinas pessoais** · [Pasta](complementos/pessoais/) · [Origem](https://github.com/BipoXDXD/codex-skills/tree/main/complementos/pessoais) · [Avisos](complementos/pessoais/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`import-memory`](complementos/pessoais/skills/import-memory/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill import-memory --dest ./import-memory` |
| [`morning`](complementos/pessoais/skills/morning/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill morning --dest ./morning` |

## playground

**Playground** · [Pasta](complementos/playground/) · [Origem](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/playground) · [Avisos](complementos/playground/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`playground`](complementos/playground/skills/playground/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill playground --dest ./playground` |

## remotion-elements

**Remotion Elements** · [Pasta](complementos/remotion-elements/) · [Origem](https://github.com/remotion-dev/remotion) · [Avisos](complementos/remotion-elements/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`remotion-elements`](complementos/remotion-elements/skills/remotion-elements/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill remotion-elements --dest ./remotion-elements` |

## roteadores

**Seleção de skills por tarefa** · [Pasta](complementos/roteadores/) · [Origem](https://github.com/BipoXDXD/codex-skills/tree/main/complementos/roteadores) · [Avisos](complementos/roteadores/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`blender-router`](complementos/roteadores/skills/blender-router/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill blender-router --dest ./blender-router` |
| [`gamedev-router`](complementos/roteadores/skills/gamedev-router/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill gamedev-router --dest ./gamedev-router` |
| [`hyperframes-router`](complementos/roteadores/skills/hyperframes-router/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill hyperframes-router --dest ./hyperframes-router` |
| [`motion-design-router`](complementos/roteadores/skills/motion-design-router/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill motion-design-router --dest ./motion-design-router` |
| [`r3f-router`](complementos/roteadores/skills/r3f-router/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill r3f-router --dest ./r3f-router` |
| [`threejs-router`](complementos/roteadores/skills/threejs-router/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill threejs-router --dest ./threejs-router` |

## session-report

**Session Report** · [Pasta](complementos/session-report/) · [Origem](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/session-report) · [Avisos](complementos/session-report/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`session-report`](complementos/session-report/skills/session-report/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill session-report --dest ./session-report` |

## slack

**Slack** · [Pasta](complementos/slack/) · [Origem](https://github.com/slackapi/slack-skills-plugin) · [Avisos](complementos/slack/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`block-kit`](complementos/slack/skills/block-kit/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill block-kit --dest ./block-kit` |
| [`create-slack-app`](complementos/slack/skills/create-slack-app/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill create-slack-app --dest ./create-slack-app` |
| [`deploy-slack-app`](complementos/slack/skills/deploy-slack-app/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill deploy-slack-app --dest ./deploy-slack-app` |
| [`slack-api`](complementos/slack/skills/slack-api/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill slack-api --dest ./slack-api` |
| [`slack-cli`](complementos/slack/skills/slack-cli/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill slack-cli --dest ./slack-cli` |
| [`slack-docs`](complementos/slack/skills/slack-docs/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill slack-docs --dest ./slack-docs` |
| [`slack-messaging`](complementos/slack/skills/slack-messaging/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill slack-messaging --dest ./slack-messaging` |
| [`slack-search`](complementos/slack/skills/slack-search/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill slack-search --dest ./slack-search` |
| [`test-slack-app`](complementos/slack/skills/test-slack-app/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill test-slack-app --dest ./test-slack-app` |

## superpowers

**Superpowers** · [Pasta](complementos/superpowers/) · [Origem](https://github.com/obra/superpowers) · [Avisos](complementos/superpowers/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`brainstorming`](complementos/superpowers/skills/brainstorming/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill brainstorming --dest ./brainstorming` |
| [`diagnosing-superpowers`](complementos/superpowers/skills/diagnosing-superpowers/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill diagnosing-superpowers --dest ./diagnosing-superpowers` |
| [`dispatching-parallel-agents`](complementos/superpowers/skills/dispatching-parallel-agents/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill dispatching-parallel-agents --dest ./dispatching-parallel-agents` |
| [`executing-plans`](complementos/superpowers/skills/executing-plans/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill executing-plans --dest ./executing-plans` |
| [`finishing-a-development-branch`](complementos/superpowers/skills/finishing-a-development-branch/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill finishing-a-development-branch --dest ./finishing-a-development-branch` |
| [`receiving-code-review`](complementos/superpowers/skills/receiving-code-review/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill receiving-code-review --dest ./receiving-code-review` |
| [`requesting-code-review`](complementos/superpowers/skills/requesting-code-review/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill requesting-code-review --dest ./requesting-code-review` |
| [`subagent-driven-development`](complementos/superpowers/skills/subagent-driven-development/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill subagent-driven-development --dest ./subagent-driven-development` |
| [`systematic-debugging`](complementos/superpowers/skills/systematic-debugging/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill systematic-debugging --dest ./systematic-debugging` |
| [`test-driven-development`](complementos/superpowers/skills/test-driven-development/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill test-driven-development --dest ./test-driven-development` |
| [`using-git-worktrees`](complementos/superpowers/skills/using-git-worktrees/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill using-git-worktrees --dest ./using-git-worktrees` |
| [`using-superpowers`](complementos/superpowers/skills/using-superpowers/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill using-superpowers --dest ./using-superpowers` |
| [`verification-before-completion`](complementos/superpowers/skills/verification-before-completion/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill verification-before-completion --dest ./verification-before-completion` |
| [`writing-plans`](complementos/superpowers/skills/writing-plans/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill writing-plans --dest ./writing-plans` |
| [`writing-skills`](complementos/superpowers/skills/writing-skills/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill writing-skills --dest ./writing-skills` |

## taste

**Taste Skill** · [Pasta](complementos/taste/) · [Origem](https://github.com/Leonxlnx/taste-skill) · [Avisos](complementos/taste/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`design-taste-frontend`](complementos/taste/skills/taste-skill/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill design-taste-frontend --dest ./design-taste-frontend` |

## workflow-audit

**Workflow Audit** · [Pasta](complementos/workflow-audit/) · [Origem](https://github.com/Terryc21/workflow-audit) · [Avisos](complementos/workflow-audit/origem.json)

| Skill | Exportar a seleção |
|---|---|
| [`plan`](complementos/workflow-audit/skills/plan/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill plan --dest ./plan` |
| [`workflow-audit`](complementos/workflow-audit/skills/workflow-audit/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --extras --skill workflow-audit --dest ./workflow-audit` |

## Equivalências

| Nome antigo ou alternativo | Onde encontrar |
|---|---|
| Supabase Postgres Best Practices | [PostgreSQL Best Practices](marketplaces/dados/plugins/sql/skills/postgres-best-practices/SKILL.md) |
| Remotion | [Remotion Best Practices](marketplaces/video/plugins/video/skills/remotion-best-practices/SKILL.md) e [Remotion Elements](complementos/remotion-elements/skills/remotion-elements/SKILL.md) |
| AWS Blocks | [AWS CDK Blocks](complementos/aws/skills/aws-cdk-blocks/SKILL.md) |
| Google Docs, Sheets, Slides e Drive | [Google Drive](#google-drive) |
| Hostinger | [Hostinger Connect](complementos/hostinger/skills/hostinger-connect/SKILL.md) |
| Higgsfield | [Geração e sites](#higgsfield) |

## Integrações do cliente

Alguns recursos são distribuídos com o cliente ou pelo catálogo de aplicativos. Consulte o fornecedor para obter essas integrações e as permissões necessárias.

- [Unity Agent Plugin](https://github.com/Unity-Technologies/unity-agent-plugin) fornece `using-unity` para projetos vinculados ao Unity. Consulte a licença do fornecedor.
- [Claude HUD](https://github.com/jarrodwatts/claude-hud) fornece o runtime exigido pelo guia complementar. O uso integrado do navegador e do computador depende do Claude.
- No Codex, use **Plugins** para as integrações oficiais, entre elas Adobe, Codex Security e Video Understanding. Funções nativas de documentos, apresentações, planilhas, modelos, páginas e administração de plugins dependem do cliente e da conta. As versões públicas de PDF e criação de plugins têm origem no [OpenAI Skills](#openai-skills).
- No Antigravity, use o próprio aplicativo para os recursos internos de automação, navegação e gerenciamento de sessões.
