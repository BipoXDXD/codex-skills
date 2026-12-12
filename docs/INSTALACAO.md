# Instalação nos cinco clientes

[Codex](#codex) · [Claude Desktop](#claude-desktop) · [Claude Code](#claude-code) · [Antigravity](#antigravity) · [Cursor](#cursor)

Há 236 skills em seis pacotes. Escolha um cliente e execute apenas os comandos dele. As instruções usam o Terminal do macOS, Python 3.11 ou mais recente e Git. O instalador e o exportador usam a biblioteca padrão do Python.

## Preparação

Com acesso ao repositório privado, clone-o uma vez.

```sh
git clone https://github.com/BipoXDXD/codex-skills.git
cd codex-skills
python3 install.py --list
```

Se já tem um checkout, entre nele e rode `git pull --ff-only`. O [README](../README.md#instalação) traz uma alternativa com GitHub CLI. Execute os comandos seguintes na raiz do checkout. A consulta `--list` funciona sem instalar a CLI do Codex.

## Escolha as skills

Use **uma das opções** abaixo no lugar de `--all` em qualquer exemplo. Uma exportação inclui só o que foi selecionado. Selecione várias skills na mesma chamada para obter um pacote parcial com todas elas.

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
python3 install.py --all --dry-run
python3 install.py --all
```

Para instalar somente uma skill em uma instalação nova, use `python3 install.py --skill fastapi`. Para um pacote completo, use `python3 install.py --package video`. Pedidos sucessivos se somam. Abra uma nova conversa e confira o pacote em Plugins. O [guia de atualização do Codex](../README.md#atualização) explica `--update` e os conflitos de versões anteriores.

## Claude Desktop

Gere um ZIP por pacote. Cada arquivo contém um único plugin, com `.claude-plugin/plugin.json` na raiz, as skills selecionadas e seus recursos.

```sh
python3 exportar.py --target claude-desktop --all --dest dist/desktop
open dist/desktop
```

1. No Claude Desktop, abra **Plugins**. Dependendo da interface, entre em **Customize → Plugins** ou abra [Plugins na web](https://claude.ai/plugins) na mesma conta.
2. Selecione **Add → Upload plugin** e escolha um ZIP. Para instalar tudo, repita para os seis arquivos. Para instalar apenas SQL, escolha `sql.zip`.
3. Abra uma conversa nova e procure a skill no menu de comandos. Se a opção de upload estiver ausente, confira as permissões de plugins da organização.

Para gerar apenas a skill FastAPI, rode o comando abaixo e envie o arquivo `dist/desktop-fastapi/development.zip` em vez do pacote completo.

```sh
python3 exportar.py --target claude-desktop --skill fastapi --dest dist/desktop-fastapi
```

O upload envia o conteúdo à conta Claude. Revise os [termos das skills](../ORIGENS.md) e os arquivos antes de enviar. Os ZIPs são plugins de skills. A seção de extensões MCP do Desktop usa outro formato. Veja o [guia de plugins do Claude](https://claude.com/docs/plugins/overview).

## Claude Code

O exportador cria um marketplace chamado `bipo-skills`. Mantenha a pasta exportada enquanto ela estiver registrada como origem local.

```sh
python3 exportar.py --target claude-code --all --dest dist/claude-code
claude plugin validate "$PWD/dist/claude-code" --strict
claude plugin marketplace add "$PWD/dist/claude-code"
for pacote in development sql design games video productivity; do
  claude plugin install "$pacote@bipo-skills" || break
done
claude plugin list
```

Para instalar apenas SQL, substitua o laço por `claude plugin install sql@bipo-skills`. Para apenas FastAPI, gere o marketplace com `--skill fastapi` em vez de `--all` e instale `development@bipo-skills`. Registre o marketplace uma única vez. Em uma nova sessão, procure `/development:fastapi` se instalou essa skill.

Consulte a [referência de plugins do Claude Code](https://code.claude.com/docs/en/plugins-reference) e o [guia de skills](https://code.claude.com/docs/en/skills).

## Antigravity

Use a CLI `agy` com suporte a plugins locais. A exportação gera um diretório com `plugin.json` e `skills/` para cada pacote.

```sh
python3 exportar.py --target antigravity --all --dest dist/antigravity
for pasta in "$PWD"/dist/antigravity/plugins/*; do
  agy plugin validate "$pasta" --strict && agy plugin install "$pasta" || break
done
agy plugin list
```

O laço usa apenas os pacotes exportados. Para instalar só Vídeo, troque `--all` por `--package video`. Para uma skill, use `--skill postgres-migrations`. Abra uma nova sessão e confirme o plugin e a skill. Verifique também se há cópias em `~/.gemini/config/skills` ou em `.agents/skills` no projeto, conforme a [documentação do Antigravity](https://antigravity.google/docs/skills/).

O Antigravity carrega até 24.000 bytes do corpo de cada `SKILL.md`. Para instruções maiores, o exportador separa uma seção em `CONTINUATION.md` na mesma pasta e inclui um link no arquivo principal. Mantenha os dois arquivos juntos. A continuação não cria uma segunda skill.

## Cursor

Escolha **um** destino. O exportador cria `skills/<id>/SKILL.md` e preserva os caminhos relativos para os diretórios de apoio. Passe o diretório `.cursor`, sem acrescentar `skills` ao final.

Para disponibilizar o catálogo na conta local do macOS, use o diretório do usuário.

```sh
python3 exportar.py --target cursor --all --dest "$HOME/.cursor"
```

Para limitar a instalação a um projeto, ajuste o caminho do projeto existente. O exemplo instala exclusivamente FastAPI.

```sh
PROJETO="$HOME/Projetos/meu-projeto"
test -d "$PROJETO" && python3 exportar.py --target cursor --skill fastapi --dest "$PROJETO/.cursor"
```

Para um pacote, use `--package sql`. Abra o projeto em uma sessão nova do Agent e procure a skill pelo ID. Se já usa `~/.agents/skills`, confira os IDs compartilhados antes de escolher `--all`. O exportador recusa colisões no destino e preserva as configurações existentes. A detecção de outras origens depende do cliente. Consulte a [documentação de skills do Cursor](https://cursor.com/docs/context/skills).

## Atualização e limites

- Rode `git pull --ff-only` antes de atualizar. No Codex, use o instalador com `--update`. Para os demais clientes, gere uma nova seleção em uma pasta vazia com outro nome, por exemplo `dist/desktop-v2`, e confira o conteúdo antes de substituir uma instalação.
- Para Claude Desktop, Claude Code e Antigravity, a pasta de saída deve ser nova. Registre apenas uma versão de cada pacote. No Cursor, se já existe uma skill, gere a nova versão em uma pasta separada e compare com a cópia local antes de substituir.
- As exportações preservam os arquivos de ícone e os guias auxiliares. Cada cliente controla como exibe ícones, nomes e comandos. Algumas instruções citam recursos específicos do Codex. Ferramentas locais e serviços de nuvem exigem acesso no ambiente em que a skill roda.
- Não são configurados servidores MCP, contas, SDKs ou credenciais dos serviços. Por exemplo, o fluxo de vídeo pode exigir FFmpeg, Node.js ou autenticação do Google. Confira os [requisitos](../README.md#requisitos-de-uso). Mantenha os pacotes no âmbito autorizado pelas [licenças de origem](../ORIGENS.md).
