# Vídeo

[Catálogo completo](../../../../CATALOGO.md) · [Instalação nos cinco clientes](../../../../docs/INSTALACAO.md)

**34 skills** · Motion Design, HyperFrames e Remotion.

Para instalar o pacote inteiro no Codex, execute `npx github:BipoXDXD/codex-skills#main --package video`. Para uma única skill, copie o comando da linha correspondente. Para outro cliente, acrescente `--target` conforme o guia de instalação.

## HyperFrames e Remotion

- `npx github:BipoXDXD/codex-skills#main --package video --update` instala as 34 skills de Vídeo.
- `npx github:BipoXDXD/codex-skills#main --package hyperframes --update` reúne as oito skills de HyperFrames, incluindo GSAP, captura de sites, mídia e referências de estilo.
- `npx github:BipoXDXD/codex-skills#main --package remotion --update` instala as 13 skills do Remotion, incluindo criação, Studio, renderização e atualização de projetos.

O instalador mantém os IDs curtos. As chamadas completas passam a usar `video:hyperframes` e `video:remotion-create`. Os guias internos do Remotion passam a apontar para uma só cópia de cada especialidade. Na instalação individual, os guias necessários acompanham a seleção sem criar entradas ativas adicionais.

Ao instalar um grupo completo, o instalador confere a cópia local antes de desativar neste perfil as versões avulsas reconhecidas do catálogo oficial. O instalador preserva suas contas. Para atualizar os guias, use este repositório. Os comandos para atualizar as bibliotecas dos projetos continuam independentes.

## Dependências

Use Node.js 22 ou superior, npm, Git e FFmpeg. A CLI do HyperFrames é executada pelo lançador em `support/standalone/hyperframes/scripts/plugin-cli.mjs`. Os relatórios de contraste e animação usam um ambiente Node separado. Para preparar esse ambiente em outro Mac, execute os comandos a seguir.

```sh
mkdir -p "$HOME/.local/share/codex-video"
npm install --prefix "$HOME/.local/share/codex-video" --save-exact @hyperframes/producer@0.10.38 sharp@0.35.6
```

O extrator de áudio do GSAP requer Python com NumPy. Os projetos do Remotion devem usar a própria instalação de React, Remotion e `@remotion/cli`, com os pacotes do Remotion na mesma versão. A licença MIT dos guias não altera os termos do produto. Consulte [origens e licenças](../../../../ORIGENS.md).

## Skills

| Skill | Instalação individual |
|---|---|
| [After Effects](skills/after-effects/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill after-effects` |
| [Animation Principles](skills/animation-principles/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill animation-principles` |
| [Beat Sync Editing](skills/beat-sync-editing/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill beat-sync-editing` |
| [Color in Motion](skills/color-motion/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill color-motion` |
| [FFmpeg](skills/ffmpeg/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill ffmpeg` |
| [Gemini API CLI](skills/gemini-api-cli/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill gemini-api-cli` |
| [Gemini Omni Flash API](skills/gemini-omni-flash-api/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill gemini-omni-flash-api` |
| [GSAP](skills/gsap/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill gsap` |
| [HyperFrames](skills/hyperframes/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill hyperframes` |
| [HyperFrames CLI](skills/hyperframes-cli/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill hyperframes-cli` |
| [HyperFrames Media](skills/media-use/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill media-use` |
| [HyperFrames Registry](skills/hyperframes-registry/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill hyperframes-registry` |
| [HyperFrames Reverse Any Video](skills/reverse-any-video/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill reverse-any-video` |
| [HyperFrames Style Sampling](skills/style-sampling/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill style-sampling` |
| [Logo Animation](skills/logo-animation/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill logo-animation` |
| [Manim Video](skills/manim-video/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill manim-video` |
| [Motion Art Direction](skills/motion-art-direction/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill motion-art-direction` |
| [Motion Background](skills/motion-background/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill motion-background` |
| [Motion Design](skills/motion-design/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill motion-design` |
| [Remotion Best Practices](skills/remotion-best-practices/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill remotion-best-practices` |
| [Remotion Captions](skills/remotion-captions/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill remotion-captions` |
| [Remotion Create](skills/remotion-create/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill remotion-create` |
| [Remotion Docs](skills/remotion-docs/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill remotion-docs` |
| [Remotion Interactivity](skills/remotion-interactivity/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill remotion-interactivity` |
| [Remotion License](skills/remotion-license/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill remotion-license` |
| [Remotion Maps](skills/remotion-maps/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill remotion-maps` |
| [Remotion Markup](skills/remotion-markup/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill remotion-markup` |
| [Remotion Multimedia](skills/remotion-multimedia/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill remotion-multimedia` |
| [Remotion Render](skills/remotion-render/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill remotion-render` |
| [Remotion SaaS](skills/remotion-saas/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill remotion-saas` |
| [Remotion Studio](skills/remotion-studio/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill remotion-studio` |
| [Remotion Upgrade](skills/remotion-upgrade/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill remotion-upgrade` |
| [Shot Composition](skills/shot-composition/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill shot-composition` |
| [Website to HyperFrames](skills/website-to-hyperframes/SKILL.md) | `npx github:BipoXDXD/codex-skills#main --skill website-to-hyperframes` |
