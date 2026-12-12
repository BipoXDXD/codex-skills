# Skills para Codex, Claude Desktop, Claude Code, Antigravity e Cursor

**510 skills distintas** em uma coleção sob a [licença MIT](LICENSE). As [236 skills dos seis pacotes](CATALOGO.md) podem ser instaladas por área, pacote ou skill. As [274 complementares](COMPLEMENTOS.md) ficam disponíveis para exportação por fonte ou skill, sem ativar cópias de plugins externos.

[Catálogo das 236 skills](CATALOGO.md) · [Origens e avisos de terceiros](ORIGENS.md) · [Instalador do Codex](install.py) · [Exportador](exportar.py)

## Instalação

Use **npx** em qualquer pasta com Node.js 18 ou superior, Git e Python 3.11+. O cliente padrão é o Codex e requer a CLI `codex`. Confira os [pré-requisitos de cada cliente](docs/INSTALACAO.md#preparação). Os comandos são independentes.

**Instalar os seis pacotes (236 skills)**
```sh
npx github:BipoXDXD/codex-skills#main --all
```

**Só SQL & PostgreSQL**
```sh
npx github:BipoXDXD/codex-skills#main --package sql
```

**Só PostgreSQL Migrations**
```sh
npx github:BipoXDXD/codex-skills#main --skill postgres-migrations
```

Use `--list` para consultar os IDs e `--dry-run` para conferir uma seleção antes de instalar.

**Baixar as 274 skills complementares em uma pasta nova**
```sh
npx github:BipoXDXD/codex-skills#main --extras --all --dest ./extras
```

Para obter os 510 arquivos de instrução com os recursos e os caminhos originais do repositório, use `git clone https://github.com/BipoXDXD/codex-skills.git`. O [catálogo complementar](COMPLEMENTOS.md) indica quais recursos precisam do cliente de origem.

| Cliente | Como instalar |
|---|---|
| [Codex](#codex) | Use os comandos acima ou acrescente `--target codex`. |
| [Claude Desktop](docs/INSTALACAO.md#claude-desktop) | Use `--target claude-desktop` e importe os ZIPs em Plugins. |
| [Claude Code](docs/INSTALACAO.md#claude-code) | Use `--target claude-code` com a CLI `claude`. |
| [Antigravity](docs/INSTALACAO.md#antigravity) | Use `--target antigravity` com a CLI `agy`. |
| [Cursor](docs/INSTALACAO.md#cursor) | Use `--target cursor` no perfil ou acrescente `--dest .cursor` no projeto. |

[Guia dos cinco clientes](docs/INSTALACAO.md) · [Seleção individual, por pacote ou completa](docs/INSTALACAO.md#escolha-as-skills)

## Codex

O npx busca o instalador no GitHub. O download inclui o catálogo e a instalação ativa apenas a seleção pedida. Para executar a partir de uma cópia local, consulte a [alternativa com Python](docs/INSTALACAO.md#execução-local).

Escolha o alcance desejado. As opções abaixo são independentes.

| O que instalar | Comando |
|---|---|
| Todos os pacotes e as 236 skills | `npx github:BipoXDXD/codex-skills#main --all` |
| Uma área inteira | `npx github:BipoXDXD/codex-skills#main --area desenvolvimento` |
| Um pacote | `npx github:BipoXDXD/codex-skills#main --package development` |
| Dois pacotes | `npx github:BipoXDXD/codex-skills#main --package sql --package development` |
| Uma única skill | `npx github:BipoXDXD/codex-skills#main --skill postgresql-code-review` |
| Duas skills | `npx github:BipoXDXD/codex-skills#main --skill postgres-migrations --skill fastapi` |
| Simular sem gravar | `npx github:BipoXDXD/codex-skills#main --all --dry-run` |

O nome de exibição usa a grafia do produto ou da sigla. Para instalar, use o ID estável à direita do nome no catálogo. Por exemplo, a skill **FastAPI** usa o ID `fastapi`.

Abra uma nova conversa no Codex e procure o nome da skill. A instalação individual preserva o nome, o ícone e a área de origem. Por exemplo, `postgres-migrations` fica no pacote **SQL & PostgreSQL**. Os guias de apoio exigidos por uma skill podem acompanhar a instalação, sem criar outras entradas ativas. Algumas especialidades exigem seleção explícita.

## Pacotes

![Pacotes de skills](docs/pacotes.png)

| Pacote | Skills | Comando |
|---|---:|---|
| [Desenvolvimento](marketplaces/desenvolvimento/plugins/development/) | 42 | `npx github:BipoXDXD/codex-skills#main --package development` |
| [SQL & PostgreSQL](marketplaces/dados/plugins/sql/) | 8 | `npx github:BipoXDXD/codex-skills#main --package sql` |
| [Design](marketplaces/design/plugins/design/) | 16 | `npx github:BipoXDXD/codex-skills#main --package design` |
| [Games & 3D](marketplaces/jogos/plugins/games/) | 113 | `npx github:BipoXDXD/codex-skills#main --package games` |
| [Vídeo](marketplaces/video/plugins/video/) | 34 | `npx github:BipoXDXD/codex-skills#main --package video` |
| [Produtividade](marketplaces/produtividade/plugins/productivity/) | 23 | `npx github:BipoXDXD/codex-skills#main --package productivity` |

## Vídeo

O [pacote Vídeo](marketplaces/video/plugins/video/) reúne 34 skills com ícones próprios. Para migrar uma instalação existente, use `npx github:BipoXDXD/codex-skills#main --package video --update`. As versões avulsas reconhecidas do HyperFrames e do Remotion são desativadas localmente após a validação do pacote. As atualizações das skills passam a vir deste repositório. Também é possível instalar só o grupo HyperFrames ou Remotion.

[Ver os 34 ícones e nomes](docs/video.png)

## Gemini e Vertex AI

| Pacote | Skills | Acesso |
|---|---|---|
| Desenvolvimento | Gemini API Development e Gemini Live API Development | Exemplos de integração com Vertex AI e credenciais locais do Google Cloud |
| Vídeo | Gemini API CLI e Gemini Omni Flash API | Comando do pacote para análise, transcrição e vídeo com Vertex AI |
| Games & 3D | Genie 4 Live World | O SDK Python usa a Gemini Developer API com a chave da CLI no Keychain do macOS. |

Para atualizar só essa família, use `npx github:BipoXDXD/codex-skills#main --package gemini --update`. A CLI passa a ser chamada por `video:gemini-api-cli`. As demais seleções continuam instaladas.

O comando do pacote utiliza as [credenciais padrão do Google Cloud (ADC)](https://docs.cloud.google.com/gemini/platform/models/start/gcp-auth). Se ainda não houver credenciais locais, configure-as com `gcloud auth application-default login`. Defina `GOOGLE_CLOUD_PROJECT` caso queira escolher o projeto explicitamente. O Vertex AI precisa estar habilitado no projeto.

Em uma instalação nova, prepare o ambiente Python uma vez e consulte os metadados do modelo, sem gerar mídia.

```sh
python3 -m venv "$HOME/.local/share/codex-gemini"
PY="$HOME/.local/share/codex-gemini/bin/python"
"$PY" -m pip install google-genai==3.9.0
VERTEX="${CODEX_HOME:-$HOME/.codex}/marketplaces/video/plugins/video/support/codex_vertex.py"
"$PY" -B "$VERTEX" check
"$PY" -B "$VERTEX" video --help
```

O comando `check` consulta apenas metadados. A geração e a análise podem consumir créditos. O script usa o endpoint global para Omni, aceita arquivos locais ou referências autorizadas em `gs://` e salva o resultado localmente. Consulte as [opções de mídia do Vertex AI](https://docs.cloud.google.com/gemini/platform/models/video/generate-videos-from-references). O binário oficial [gemini-api](https://github.com/google-gemini/gemini-api-cli) é opcional e usa a Gemini Developer API com autenticação própria.

### Genie 4 no macOS

O [Genie 4](https://aistudio.google.com/docs/genie.md) usa a Gemini Developer API. Com o ambiente Python acima e a [CLI oficial](https://github.com/google-gemini/gemini-api-cli) instalada, confira a origem da credencial com `gemini-api whoami`. Se faltar a chave, use `gemini-api auth login` no Terminal e salve-a no Keychain. O script do pacote lê o item em memória ao criar o cliente Python. Não é preciso exportar a chave nem gravá-la no repositório.

Para testar somente a consulta ao modelo, execute o comando abaixo.

```sh
GENIE="${CODEX_HOME:-$HOME/.codex}/marketplaces/jogos/plugins/games/skills/genie-4-live-world/scripts"
"$HOME/.local/share/codex-gemini/bin/python" -I -B "$GENIE/genie_client.py"
```

Uma resposta positiva confirma a visibilidade do modelo. A geração interativa requer acesso pago e cota disponível. A autenticação do Vertex AI usada pelo pacote Vídeo permanece separada.

## Notion e Obsidian

O pacote **Produtividade** inclui 12 skills do Notion, sete do Obsidian e quatro de pesquisa, agenda e e-mail. Para instalar o pacote, rode `npx github:BipoXDXD/codex-skills#main --package productivity`. Para escolher uma de cada aplicativo, rode `npx github:BipoXDXD/codex-skills#main --skill notion-database-designer --skill obsidian-markdown`.

- **Notion** requer uma conexão autorizada no Codex. Se já tiver um conector ou MCP ativo, reutilize-o. Para uma configuração nova, registre o servidor com `codex mcp add Notion --url https://mcp.notion.com/mcp`. Caso ainda falte autorização, use `codex mcp login Notion`. O instalador das skills não configura contas nem lê páginas.
- **Obsidian** oferece Markdown, Bases e JSON Canvas para arquivos locais. Para usar a CLI, abra o aplicativo com a opção de CLI habilitada. Os fluxos de Obsidian Headless, Defuddle e Knap são opcionais. Se já usa o plugin avulso do Obsidian, desative a cópia avulsa no Codex para evitar repetição.

## Instalações anteriores

O catálogo passou de 31 para seis pacotes. Os IDs individuais das skills foram preservados. Uma chamada qualificada antiga, como `backend:fastapi`, passa a usar `development:fastapi`. No instalador, `--package backend` continua selecionando o grupo anterior de oito skills, agora dentro de Desenvolvimento. Os nomes antigos aceitos ficam em [legacy.json](docs/legacy.json).

Para migrar uma instalação da versão anterior gerenciada por este script, use `npx github:BipoXDXD/codex-skills#main --all --update`. Isso instala todas as 236 skills, inclusive se a instalação antiga era parcial. A migração confere os arquivos gerenciados e interrompe a operação se houver edições locais ou pacotes antigos desativados manualmente. Uma instalação personalizada que usa os mesmos marketplaces sem o marcador de gerenciamento é preservada.

## Como o instalador funciona

- O instalador usa a CLI oficial para registrar apenas os marketplaces selecionados e instalar seus pacotes. O destino é `$CODEX_HOME/marketplaces` ou `~/.codex/marketplaces`. Ele não põe as skills na seção Pessoal.
- Pedidos sucessivos são cumulativos. Repetir o mesmo comando preserva as instalações. Pedir um pacote completo depois de uma skill individual amplia a seleção.
- Se uma skill pessoal ativa tem o mesmo ID, desative a original no Codex antes de instalar a cópia empacotada. Confira também as originais compartilhadas em `~/.agents/skills`.
- Uma área já gerenciada por outra fonte continua intacta. Se a seleção já está presente nela, o instalador avisa e pula essa área. Se há um conflito, interrompe a operação. Não apague uma instalação antiga para resolver conflitos sem conferir primeiro o que ela contém.
- Os marketplaces ativos precisam de suas pastas de origem. Depois de instalar no Codex, as cópias gerenciadas independem do cache do npx e da pasta do checkout.
- Para uma instalação nova, a pasta pessoal `skills/hyperframes` é dispensável para os três guias de edição deste repositório. Os auxiliares estão em `marketplaces/video/plugins/video/support/standalone/hyperframes`. Versões anteriores à 2.0.2 do pacote de edição podem depender do diretório pessoal.
- O instalador preserva os aplicativos, os servidores MCP e as opções de seleção das skills. Não distribui tokens ou credenciais. As ferramentas externas de cada integração continuam exigindo instalação e autenticação próprias.

## Atualização

No Codex, repita o comando com `--update`. O exemplo atualiza os seis pacotes e inclui qualquer skill nova do catálogo.

```sh
npx github:BipoXDXD/codex-skills#main --all --update
```

Para atualizar apenas um pacote inteiro, use `npx github:BipoXDXD/codex-skills#main --package sql --update`. Para manter uma seleção parcial, use `npx github:BipoXDXD/codex-skills#main --skill postgres-migrations --update`. A atualização conserva as outras skills selecionadas que ainda fazem parte do pacote. Skills retiradas do catálogo saem da instalação gerenciada ao atualizar o pacote. A verificação de integridade interrompe a atualização se encontrar modificações locais na área gerenciada.

## Verificação

Para verificar a instalação gerenciada no perfil atual sem modificá-la, use `npx github:BipoXDXD/codex-skills#main --all --dry-run`. Se houver arquivos faltando no cache, repita a seleção desejada sem `--dry-run` para reinstalá-los. Se o instalador detectar arquivos modificados, confira as mudanças antes de usar `--update`.

Para executar os testes automatizados, rode o comando abaixo na raiz de uma cópia local do repositório.

```sh
python3 -m unittest discover -s tests -v
```

Os testes verificam seleções individuais, ícones, conflitos, instalação incremental e os quatro formatos de exportação em diretórios temporários. Use um ambiente com `google-genai` para incluir os testes de Gemini e Vertex AI. Os testes de integração precisam da CLI do Codex. O instalador não executa tarefas de produção nem instala dependências de cada projeto.

Para conferir cada skill isoladamente nos cinco formatos, execute também a matriz com a CLI do Codex no PATH.

```sh
python3 tests/verify_matrix.py
```

A matriz cria um perfil temporário por skill, instala pelo Codex e compara os arquivos com as quatro exportações. Verifica os ZIPs, os recursos de apoio e a integridade das instruções, inclusive as continuações do Antigravity. Esse teste não abre os demais aplicativos nem envia arquivos a contas externas.

## Requisitos de uso

Para o lançador de vídeo, tenha Node.js e npm no PATH. O primeiro uso pode baixar a versão fixada do HyperFrames. Alguns auxiliares exigem Python com NumPy e FFmpeg com suporte a drawtext. Os motores de jogos, SDKs, serviços de IA, servidores de linguagem e conectores externos continuam independentes. Consulte o arquivo SKILL.md de cada fluxo antes de executá-lo, especialmente se envolver serviços pagos.
