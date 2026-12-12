# Instalação nos cinco clientes

[Codex](#codex) · [Claude Desktop](#claude-desktop) · [Claude Code](#claude-code) · [Antigravity](#antigravity) · [Cursor](#cursor)

Há 236 skills em seis pacotes e [274 complementares](../COMPLEMENTOS.md). Escolha o cliente e execute o comando correspondente no Terminal. Os exemplos usam macOS.

## Preparação

Use Node.js 18+ com npm e npx, Git e Python 3.11+. O npx chama o instalador Python incluído no pacote. No Codex, Claude Code e Antigravity, instale também a CLI do cliente escolhido.

Para consultar o catálogo público, execute o comando abaixo sem incluir tokens ou credenciais.

```sh
npx github:BipoXDXD/codex-skills#main --list
```

O npx baixa o pacote diretamente da branch `main`. Você pode executar os comandos de qualquer pasta. O npm pode pedir confirmação no primeiro uso. Para fixar uma revisão, troque `#main` por `#` seguido do hash do commit que contém o instalador npx.

## Escolha as skills

Use **uma das opções** abaixo no lugar de `--all` em qualquer exemplo. Para uma seleção parcial, repita `--skill` na mesma chamada. Para verificar os pacotes e as quantidades sem instalar, acrescente `--dry-run` ao comando escolhido.

| Seleção | Opção |
|---|---|
| Catálogo completo | `--all` |
| Desenvolvimento · 42 | `--package development` |
| SQL & PostgreSQL · 8 | `--package sql` |
| Design · 16 | `--package design` |
| Games & 3D · 113 | `--package games` |
| Vídeo · 34 | `--package video` |
| Produtividade · 23 | `--package productivity` |
| Dois pacotes | `--package development --package sql` |
| Só FastAPI | `--skill fastapi` |
| Duas skills de SQL | `--skill postgres-migrations --skill postgresql-code-review` |
| Grupos HyperFrames e Remotion dentro de Vídeo | `--package hyperframes --package remotion` |

Consulte os IDs no [catálogo](../CATALOGO.md). A seleção também aceita `--area` e os [grupos anteriores](legacy.json). Os guias de apoio podem acompanhar uma skill como `GUIDE.md`, sem criar outra entrada ativa.

Antes de instalar, procure o mesmo ID nas skills pessoais, nos plugins e nas pastas compartilhadas. Use uma origem por skill. Se o pacote Vídeo já inclui HyperFrames e Remotion, dispense os plugins avulsos. No Claude, confira também se o plugin já foi sincronizado pela conta.

## Codex

Requer a [CLI com suporte a plugins](https://developers.openai.com/plugins/build/plugins). Simule a instalação e depois aplique a seleção.

```sh
npx github:BipoXDXD/codex-skills#main --all --dry-run
npx github:BipoXDXD/codex-skills#main --all
```

Para instalar somente uma skill em uma instalação nova, use `npx github:BipoXDXD/codex-skills#main --skill fastapi`. Para um pacote completo, use `npx github:BipoXDXD/codex-skills#main --package video`. Pedidos sucessivos se somam. Abra uma nova conversa e confira o pacote em Plugins. O [guia de atualização do Codex](../README.md#atualização) explica `--update` e os conflitos de versões anteriores.

## Claude Desktop

Gere um ZIP por pacote. Cada arquivo contém um único plugin, com `.claude-plugin/plugin.json` na raiz, as skills selecionadas e seus recursos.

```sh
npx github:BipoXDXD/codex-skills#main --target claude-desktop --all --dest dist/desktop
open dist/desktop
```

1. No Claude Desktop, abra **Plugins**. Dependendo da interface, entre em **Customize → Plugins** ou abra [Plugins na web](https://claude.ai/plugins) na mesma conta.
2. Selecione **Add → Upload plugin** e escolha um ZIP. Para instalar tudo, repita para os seis arquivos. Para instalar apenas SQL, escolha `sql.zip`.
3. Abra uma conversa nova e procure a skill no menu de comandos. Se a opção de upload estiver ausente, confira as permissões de plugins da organização.

Para gerar apenas a skill FastAPI, rode o comando abaixo e envie o arquivo `dist/desktop-fastapi/development.zip` em vez do pacote completo.

```sh
npx github:BipoXDXD/codex-skills#main --target claude-desktop --skill fastapi --dest dist/desktop-fastapi
```

O upload envia o conteúdo à conta Claude. Revise os [termos das skills](../ORIGENS.md) e os arquivos antes de enviar. Os ZIPs são plugins de skills. A seção de extensões MCP do Desktop usa outro formato. Veja o [guia de plugins do Claude](https://claude.com/docs/plugins/overview).

## Claude Code

Use a CLI `claude`. Este comando valida o marketplace, registra a origem local `bipo-skills` e instala os pacotes.

```sh
npx github:BipoXDXD/codex-skills#main --target claude-code --all
claude plugin list
```

Para instalar só SQL, troque `--all` por `--package sql`. Para instalar só FastAPI, use `--skill fastapi`. Em uma nova sessão, procure `/development:fastapi` se instalou essa skill.

A origem fica em `~/.claude/bipo-skills` ou em `$CLAUDE_CONFIG_DIR/bipo-skills`. Mantenha a pasta enquanto estiver registrada. Selecione os pacotes desejados na mesma chamada. Se já existir um marketplace diferente com esse nome, o instalador preserva a origem. Para gerar somente os arquivos sem registrar nada, acrescente `--dest dist/claude-code` e escolha uma pasta nova.

Consulte a [referência de plugins do Claude Code](https://code.claude.com/docs/en/plugins-reference) e o [guia de skills](https://code.claude.com/docs/en/skills).

## Antigravity

Use a CLI `agy` com suporte a plugins locais. O instalador valida os pacotes em modo estrito antes de instalá-los. Escolha uma das alternativas.

| Seleção | Comando |
|---|---|
| Tudo | `npx github:BipoXDXD/codex-skills#main --target antigravity --all` |
| Vídeo | `npx github:BipoXDXD/codex-skills#main --target antigravity --package video` |
| PostgreSQL Migrations | `npx github:BipoXDXD/codex-skills#main --target antigravity --skill postgres-migrations` |

Confira o resultado com `agy plugin list` e abra uma nova sessão. Selecione as skills do mesmo pacote juntas. Se a seleção entrar em conflito com um plugin instalado, o instalador interrompe a operação. Acrescente `--dest dist/antigravity` para somente exportar em uma pasta nova. Verifique também as cópias em `~/.gemini/config/skills` ou em `.agents/skills` no projeto, conforme a [documentação do Antigravity](https://antigravity.google/docs/skills/).

O Antigravity carrega até 24.000 bytes do corpo de cada `SKILL.md`. Para instruções maiores, o exportador separa uma seção em `CONTINUATION.md` na mesma pasta e inclui um link no arquivo principal. Mantenha os dois arquivos juntos. A continuação não cria uma segunda skill.

## Cursor

Escolha **um** destino. O exportador cria `skills/<id>/SKILL.md` e preserva os caminhos relativos para os diretórios de apoio. Passe o diretório `.cursor`, sem acrescentar `skills` ao final.

Por padrão, o instalador usa `~/.cursor` no seu perfil.

```sh
npx github:BipoXDXD/codex-skills#main --target cursor --all
```

Para limitar a instalação a um projeto, ajuste o caminho do projeto existente. O exemplo instala exclusivamente FastAPI.

```sh
PROJETO="$HOME/Projetos/meu-projeto"
test -d "$PROJETO" && npx github:BipoXDXD/codex-skills#main --target cursor --skill fastapi --dest "$PROJETO/.cursor"
```

Para um pacote, use `--package sql`. Abra o projeto em uma sessão nova do Agent e procure a skill pelo ID. Se já usa `~/.agents/skills`, confira os IDs compartilhados antes de escolher `--all`. O exportador recusa colisões no destino e preserva as configurações existentes. A detecção de outras origens depende do cliente. Consulte a [documentação de skills do Cursor](https://cursor.com/docs/context/skills).

## Complementos

Para obter arquivos adicionais sem alterar os perfis, use `--extras` com uma pasta de destino nova. O [catálogo de complementos](../COMPLEMENTOS.md) lista todas as fontes e os comandos individuais. Para instalar nos clientes, verifique antes se o plugin de origem já fornece a mesma skill.

| Seleção | Comando |
|---|---|
| Todas as fontes | `npx github:BipoXDXD/codex-skills#main --extras --all --dest ./extras` |
| Backend Design | `npx github:BipoXDXD/codex-skills#main --extras --package backend-design --dest ./backend` |
| Uma skill | `npx github:BipoXDXD/codex-skills#main --extras --skill migration-safety --dest ./migracoes` |

## Execução local

Se preferir executar o instalador diretamente do checkout, use os comandos abaixo.

```sh
git clone https://github.com/BipoXDXD/codex-skills.git
cd codex-skills
python3 cli.py --list
```

Substitua `npx github:BipoXDXD/codex-skills#main` por `python3 cli.py` nos exemplos. Os comandos originais `python3 install.py` para Codex e `python3 exportar.py --target ... --dest ...` para exportação também continuam disponíveis.

## Atualização e limites

- No Codex, repita a seleção com `--update`. Se estiver usando um checkout local, rode `git pull --ff-only` antes de atualizar. Para os demais clientes, gere uma seleção com uma nova pasta de destino, por exemplo `--dest dist/desktop-v2`, e confira o conteúdo antes de substituir uma instalação.
- Para Claude Desktop, Claude Code e Antigravity, a pasta de saída deve ser nova. Registre apenas uma versão de cada pacote. No Cursor, se já existe uma skill, gere a nova versão em uma pasta separada e compare com a cópia local antes de substituir.
- As exportações preservam os arquivos de ícone e os guias auxiliares. Cada cliente controla como exibe ícones, nomes e comandos. Algumas instruções citam recursos específicos do Codex. Ferramentas locais e serviços de nuvem exigem acesso no ambiente em que a skill roda.
- Não são configurados servidores MCP, contas, SDKs ou credenciais dos serviços. Por exemplo, o fluxo de vídeo pode exigir FFmpeg, Node.js ou autenticação do Google. Confira os [requisitos](../README.md#requisitos-de-uso). Mantenha os pacotes no âmbito autorizado pelas [licenças de origem](../ORIGENS.md).
