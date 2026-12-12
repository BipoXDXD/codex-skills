# Skills para o Codex

31 pacotes com 202 skills em seis áreas. Cada pacote tem sua pasta, ícone, manifestos e instruções. Você pode começar com uma skill e adicionar outras depois, dentro do mesmo pacote.

[Catálogo das 202 skills](CATALOGO.md) · [Origens e licenças](ORIGENS.md) · [Instalador](install.py)

## Instalação

Use Python 3.11 ou superior, Git e a CLI do Codex com o comando `codex plugin`. Em um Mac com o GitHub CLI autenticado na conta que tem acesso a este repositório privado, rode os comandos abaixo. Se já clonou o repositório, entre na pasta existente.

```sh
git -c credential.helper= -c 'credential.helper=!gh auth git-credential' clone https://github.com/BipoXDXD/codex-skills.git
cd codex-skills
python3 install.py --list
```

Se o Git já tem acesso ao repositório por HTTPS, basta usar `git clone https://github.com/BipoXDXD/codex-skills.git`. No Windows, substitua `python3` por `py -3.11` ou uma versão superior.

Escolha o alcance desejado. As opções abaixo são independentes.

| O que instalar | Comando |
|---|---|
| Todos os pacotes e as 202 skills | `python3 install.py --all` |
| Uma área inteira | `python3 install.py --area desenvolvimento` |
| Um pacote | `python3 install.py --package backend` |
| Dois pacotes | `python3 install.py --package sql --package backend` |
| Uma única skill | `python3 install.py --skill postgresql-code-review` |
| Duas skills | `python3 install.py --skill postgres-migrations --skill fastapi` |
| Simular sem gravar | `python3 install.py --all --dry-run` |

Abra uma nova conversa no Codex e procure o nome da skill. A instalação individual preserva o nome, o ícone e a área de origem. Por exemplo, `postgres-migrations` fica no pacote **SQL & PostgreSQL**. Os guias de apoio exigidos por uma skill podem acompanhar a instalação, sem criar outras entradas ativas. Algumas especialidades exigem seleção explícita.

## Pacotes

| Área | Pacote | Skills | Comando |
|---|---|---:|---|
| Dados | [SQL & PostgreSQL](marketplaces/dados/plugins/sql/) | 8 | `python3 install.py --package sql` |
| Desenvolvimento | [Backend](marketplaces/desenvolvimento/plugins/backend/) | 8 | `python3 install.py --package backend` |
| Desenvolvimento | [Python](marketplaces/desenvolvimento/plugins/python/) | 4 | `python3 install.py --package python` |
| Desenvolvimento | [Go](marketplaces/desenvolvimento/plugins/go/) | 6 | `python3 install.py --package go` |
| Desenvolvimento | [C# & .NET](marketplaces/desenvolvimento/plugins/dotnet/) | 3 | `python3 install.py --package dotnet` |
| Desenvolvimento | [Java](marketplaces/desenvolvimento/plugins/java/) | 3 | `python3 install.py --package java` |
| Desenvolvimento | [Frontend](marketplaces/desenvolvimento/plugins/frontend/) | 6 | `python3 install.py --package frontend` |
| Desenvolvimento | [Android](marketplaces/desenvolvimento/plugins/android/) | 3 | `python3 install.py --package android` |
| Desenvolvimento | [DevOps](marketplaces/desenvolvimento/plugins/devops/) | 4 | `python3 install.py --package devops` |
| Desenvolvimento | [Engenharia de software](marketplaces/desenvolvimento/plugins/engineering/) | 4 | `python3 install.py --package engineering` |
| Desenvolvimento | [Segurança de aplicações](marketplaces/desenvolvimento/plugins/appsec/) | 2 | `python3 install.py --package appsec` |
| Desenvolvimento | [Gemini API](marketplaces/desenvolvimento/plugins/gemini/) | 5 | `python3 install.py --package gemini` |
| Desenvolvimento | [Three.js](marketplaces/desenvolvimento/plugins/threejs/) | 25 | `python3 install.py --package threejs` |
| Desenvolvimento | [React Three Fiber](marketplaces/desenvolvimento/plugins/r3f/) | 11 | `python3 install.py --package r3f` |
| Design | [Design de interfaces](marketplaces/design/plugins/ui/) | 9 | `python3 install.py --package ui` |
| Design | [Pesquisa e estratégia UX](marketplaces/design/plugins/ux/) | 5 | `python3 install.py --package ux` |
| Design | [Design gráfico](marketplaces/design/plugins/visual-design/) | 2 | `python3 install.py --package visual-design` |
| Jogos | [Godot](marketplaces/jogos/plugins/godot/) | 16 | `python3 install.py --package godot` |
| Jogos | [Unity Gameplay](marketplaces/jogos/plugins/unity-gameplay/) | 9 | `python3 install.py --package unity-gameplay` |
| Jogos | [Unreal Engine](marketplaces/jogos/plugins/unreal/) | 6 | `python3 install.py --package unreal` |
| Jogos | [Roblox Studio](marketplaces/jogos/plugins/roblox/) | 8 | `python3 install.py --package roblox` |
| Jogos | [Motores 2D](marketplaces/jogos/plugins/engines/) | 8 | `python3 install.py --package engines` |
| Jogos | [Game Design](marketplaces/jogos/plugins/game-design/) | 15 | `python3 install.py --package game-design` |
| Jogos | [Programação de jogos](marketplaces/jogos/plugins/gameplay/) | 8 | `python3 install.py --package gameplay` |
| Jogos | [Arte e áudio para jogos](marketplaces/jogos/plugins/game-art/) | 4 | `python3 install.py --package game-art` |
| Jogos | [Publicação de jogos](marketplaces/jogos/plugins/game-publishing/) | 2 | `python3 install.py --package game-publishing` |
| Produtividade | [Google Workspace](marketplaces/produtividade/plugins/google-workspace/) | 2 | `python3 install.py --package google-workspace` |
| Produtividade | [Pesquisa](marketplaces/produtividade/plugins/research/) | 1 | `python3 install.py --package research` |
| Produtividade | [Catálogo de skills](marketplaces/produtividade/plugins/skill-discovery/) | 1 | `python3 install.py --package skill-discovery` |
| Vídeo | [Motion Design](marketplaces/video/plugins/motion/) | 9 | `python3 install.py --package motion` |
| Vídeo | [Edição de vídeo](marketplaces/video/plugins/video-editing/) | 5 | `python3 install.py --package video-editing` |

![Ícones dos pacotes locais](docs/pacotes.png)

## Como o instalador funciona

- O instalador usa a CLI oficial para registrar apenas os marketplaces selecionados e instalar seus pacotes. O destino é `$CODEX_HOME/marketplaces` ou `~/.codex/marketplaces`. Ele não põe as skills na seção Pessoal.
- Pedidos sucessivos são cumulativos. Repetir o mesmo comando preserva as instalações. Pedir um pacote completo depois de uma skill individual amplia a seleção.
- Se uma skill pessoal ativa tem o mesmo ID, desative a original no Codex antes de instalar a cópia empacotada. Confira também as originais compartilhadas em `~/.agents/skills`.
- Uma área já gerenciada por outra fonte continua intacta. Se a seleção já está presente nela, o instalador avisa e pula essa área. Se há um conflito, interrompe a operação. Não apague uma instalação antiga para resolver conflitos sem conferir primeiro o que ela contém.
- Os marketplaces ativos precisam de suas pastas de origem. Depois de instalar por este script, o checkout Git pode ser movido sem afetar as cópias gerenciadas. Guarde o checkout se quiser atualizar.
- Para uma instalação nova, a pasta pessoal `skills/hyperframes` é dispensável para os três guias de edição deste repositório. Os auxiliares estão em `marketplaces/video/plugins/video-editing/support/standalone/hyperframes`. Versões anteriores à 2.0.2 do pacote de edição podem depender do diretório pessoal.
- O instalador preserva os aplicativos, os servidores MCP e as opções de seleção das skills. Não distribui tokens ou credenciais. As ferramentas externas de cada integração continuam exigindo instalação e autenticação próprias.

## Atualização

No checkout usado para instalar, atualize o Git e reaplique a seleção desejada. O exemplo atualiza todos os pacotes e inclui qualquer skill nova do catálogo.

```sh
git pull --ff-only
python3 install.py --all --update
```

Para atualizar apenas um pacote inteiro, use `python3 install.py --package sql --update`. Para manter uma seleção parcial, use `python3 install.py --skill postgres-migrations --update`. A atualização conserva outras skills já selecionadas no mesmo pacote. A verificação de integridade interrompe a atualização se encontrar modificações locais na área gerenciada.

## Verificação

```sh
python3 -m unittest discover -s tests -v
```

Os testes verificam as seleções individuais, os ícones, os conflitos e o fluxo incremental em diretórios temporários. Os testes de integração precisam da CLI do Codex. O instalador não executa tarefas de produção nem instala dependências de cada projeto.

## Requisitos de uso

Para o lançador de vídeo, tenha Node.js e npm no PATH. O primeiro uso pode baixar a versão fixada do HyperFrames. Alguns auxiliares exigem Python com NumPy e FFmpeg com suporte a drawtext. Os motores de jogos, SDKs, serviços de IA, servidores de linguagem e conectores externos continuam independentes. Consulte o arquivo SKILL.md de cada fluxo antes de executá-lo, especialmente se envolver serviços pagos.
