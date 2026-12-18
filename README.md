# Montar equipe: acervo de agentes e skills para o Claude Code

Repositório central de **agentes (subagents), skills, comandos e regras do Claude Code** para reutilizar em vários projetos. Em vez de instalar tudo, você monta para cada projeto uma **equipe pequena**, só com os itens que ele usa. Quem escolhe a equipe é a skill `montar-equipe`, a partir de um mapa de funções.

O acervo reúne material de vários projetos abertos (créditos e licenças em [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)), com parte das descrições reescritas em português no formato "Use para… / Não use para…".

**Conteúdo:** a lista completa, com a descrição e a contagem de cada pack, está em [CATALOGO.md](CATALOGO.md).

**Requisitos:** [Claude Code](https://claude.com/claude-code), Windows PowerShell 5.1 ou superior (o instalador é um script PowerShell) e Python 3 para os scripts de consulta e catálogo.

## Como usar

**Uma vez por máquina** (PowerShell):

```powershell
git clone https://github.com/fguazelli/montar-equipe.git
cd montar-equipe
.\instalar.ps1 -Itens montar-equipe -Global
[Environment]::SetEnvironmentVariable('AGENTES_SKILLS_REPO', (Get-Location).Path, 'User')
```

Isso instala a skill `montar-equipe` no seu perfil global e diz a ela onde está o repositório.

**Em cada projeto:**

1. Abra o Claude Code na pasta do projeto e peça:
   > Monte a equipe para este projeto. Objetivo: …
2. Confira a proposta (até 8 agentes e 15 skills, cada um com o motivo) e aprove ou ajuste.
3. A skill instala os itens em `<projeto>/.claude` e registra no `CLAUDE.md` do projeto quando usar cada um.
4. Abra uma **nova sessão** do Claude Code no projeto para carregar a equipe.

Quando o objetivo mudar, peça "revise a equipe": ela aponta o que tirar e o que falta.

## Por que poucos itens por projeto

O Claude Code lê a descrição de **todos** os agentes e skills instalados para decidir qual usar. Centenas de itens gastam contexto, e itens parecidos competem entre si: o Claude escolhe pior. Por isso:

- **No projeto:** só a equipe montada para ele.
- **No perfil global** (`~/.claude/agents` e `~/.claude/skills`): só a `montar-equipe` e os poucos itens que você usa em qualquer projeto. O que está no global entra em todas as sessões e compete com a equipe.
- **Packs inteiros:** só os pequenos. Packs grandes como `ecc-core` (157 itens), `open-design` (154) e `openmotion` (113) servem para escolher itens, nunca para instalar inteiros.

## Mapa de funções

O acervo junta várias fontes, e a mesma função aparece em mais de uma: há pelo menos dois revisores de código, dois especialistas em SEO etc. O [funcoes.json](funcoes.json) resolve isso: para cada função comum de um projeto, diz qual item usar (o **canônico**), quando trocar por uma **alternativa** e quais **variantes** existem por linguagem ou ferramenta. A `montar-equipe` parte dele e só usa a busca livre para o que o mapa não cobre.

O mapa também aparece no início do [CATALOGO.md](CATALOGO.md). Funções com `"aprovado": false` são rascunho e ainda podem mudar.

## Instalação manual (sem a skill)

Prefira instalar **itens pelo nome**, consultando o [CATALOGO.md](CATALOGO.md) e o mapa de funções. Regras de código entram como `rules/<tema>`:

```powershell
.\instalar.ps1 -Itens planner,code-reviewer,python-reviewer,python-testing,rules/common,rules/python -Destino C:\caminho\projeto
```

| Quero… | Comando |
|---|---|
| Ver todos os packs | `.\instalar.ps1 -Listar` |
| Instalar itens num projeto | `.\instalar.ps1 -Itens code-reviewer,docx -Destino C:\caminho\projeto` |
| Instalar um pack pequeno inteiro | `.\instalar.ps1 -Packs claude-skills-produto -Destino C:\caminho\projeto` |
| Instalar no perfil global | acrescente `-Global` no lugar de `-Destino` |
| Ver o que seria feito, sem copiar | acrescente `-Simular` |
| Atualizar itens já instalados | acrescente `-Sobrescrever` |
| Remover um pack instalado | `.\instalar.ps1 -Remover claude-skills-produto -Destino C:\caminho\projeto` |
| Remover um item avulso | apague o arquivo ou a pasta dele em `<projeto>\.claude\` |

O script copia para `.claude/agents`, `.claude/skills`, `.claude/commands` e `.claude/rules` do destino e registra o que instalou em `.claude/.agentes-e-skills.json`. Itens que já existem no destino são mantidos, a menos que você use `-Sobrescrever`. Depois de instalar, abra uma nova sessão do Claude Code.

> Se o PowerShell bloquear o script, rode uma vez: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

## Por onde começar

Pontos de partida por tipo de projeto: os packs onde procurar e os itens canônicos do mapa de funções para começar. A `montar-equipe` faz essa escolha sozinha; a tabela serve para quem instala à mão ou quer conferir a proposta.

| Tipo de projeto | Packs onde procurar | Comece por |
|---|---|---|
| Qualquer projeto de código | `ecc-core`, `claude-skills-tecnologia` | `planner`, `code-reviewer`, `security-reviewer`, `tdd-guide`, `rules/common` |
| Python / Django / FastAPI | `ecc-python`, `ecc-dados` | `python-reviewer`, `python-patterns`, `python-testing`, `rules/python` |
| Web (TS, React, Next, Vue) | `ecc-javascript`, `anthropic` | `typescript-reviewer`, `react-patterns`, `frontend-design`, `rules/typescript` |
| Java / Kotlin / Spring | `ecc-jvm`, `ecc-dados` | `java-reviewer`, `springboot-patterns`, `springboot-tdd`, `rules/java` |
| Infra e DevOps | `ecc-infra` | `deployment-patterns`, `docker-patterns`, `kubernetes-patterns` |
| Agentes e LLMs | `ecc-agentes-ia`, `claude-skills-ia`, `anthropic` | `agent-designer`, `senior-prompt-engineer`, `eval-harness`, `claude-api` |
| Documentos (Word, Excel, PowerPoint, PDF) | `anthropic` | `docx`, `xlsx`, `pptx`, `pdf` |
| Conteúdo e redes sociais | `conteudo`, `claude-skills-marketing`, `agency-marketing` | `head-of-content`, `social-media-manager`, `copy-editing` |
| Gestão, estratégia e operações | `claude-skills-gestao`, `agency-specialized`, `agency-project-management` | `senior-pm`, `process-mapper`, `business-strategist`, `financial-analyst` |
| Vendas e propostas | `claude-skills-comercial`, `agency-sales` | `rfp-responder`, `commercial-forecaster`, `sales-outbound-strategist` |
| Produto | `claude-skills-produto`, `agency-product` | `product-manager-toolkit`, `agile-product-owner`, `interview-mapper` |
| Pesquisa e leitura | `claude-skills-pesquisa`, `ecc-pesquisa`, `agency-research` | `research`, `research-synthesist`, `deepread` |
| Produtividade pessoal | `claude-skills-produtividade` | `capture`, `deep-work`, `roast` |
| Design de interface | `agency-design`, `anthropic` | `design-ui-designer`, `frontend-design` (para o Figma, use o plugin oficial do Figma) |
| Vídeo e motion | `hyperframes`, `ecc-midia`, `openmotion` | `hyperframes` ou `remotion-video-creation` |
| Decks, posters e peças visuais | `anthropic`, `open-design` | `pptx`, `canvas-design` e 1 ou 2 skills do `open-design` |

## Packs

| Grupo | Packs | O que são |
|---|---|---|
| Agentes de negócio e especialistas | `agency-*` (18 packs) | Acervo de 284 agentes por área: engenharia, marketing, especializados, produto, vendas, segurança etc. Inclui as **17 descrições revisadas em português** e o agente novo **Transformation Portfolio Manager** (14/12/2026). |
| Engenharia (ECC) | `ecc-core` e `ecc-<tema>` (23 packs) | Agentes revisores e resolvedores de build por linguagem, skills de padrões e testes, comandos slash (`/plan`, `/code-review`, `/tdd`…) e regras por linguagem. |
| Skills oficiais | `anthropic` | docx, pdf, pptx, xlsx, skill-creator, mcp-builder, frontend-design, webapp-testing e outras. |
| Conteúdo | `conteudo` | `head-of-content` e `social-media-manager`, cada uma com 150 sub-skills numeradas, traduzidas para o português. |
| Design e vídeo | `open-design`, `openmotion`, `hyperframes` | Skills para as ferramentas Open Design, OpenMotion e HyperFrames. |
| Produtos digitais | `produtos-digitais` | Skill `produto-digital` (criar e melhorar produtos de baixo ticket) e agente `gestor-de-produtos` (decidir o portfólio). |
| Influenciador de IA | `influenciador-ia` | `digital-product`, `influencer-content-engine`, `charsheet-soul`, `ugc-influencer-video`, traduzidas para o português. A `content-engine` foi renomeada para não colidir com a do ECC. |
| Pesquisa | `agent-reach` | Leitura de conteúdo em redes e plataformas (exige a CLI `agent-reach`). |

## Estrutura

```
montar-equipe/
├── .claude/skills/curar-acervo/  # skill local: avaliar e incluir fontes novas
├── instalar.ps1            # instalador
├── packs.json              # descrição e contagem de cada pack
├── funcoes.json            # mapa de funções: item canônico e alternativas (editado à mão)
├── CATALOGO.md             # lista completa (gerada)
├── packs/
│   └── <pack>/
│       ├── agents/*.md     # → .claude/agents/
│       ├── skills/<nome>/  # → .claude/skills/<nome>/
│       ├── commands/*.md   # → .claude/commands/
│       └── rules/<tema>/   # → .claude/rules/<tema>/
├── referencias/            # LEIA-ME das revisões, playbooks NEXUS do agency-agents, colisões
├── licencas/               # licenças das fontes
└── scripts/
    ├── avaliar.py          # avalia uma fonte nova pelo método (planilha em referencias/)
    ├── gerar-catalogo.py   # regenera CATALOGO.md e packs.json
    └── importar-acervo.py  # reimporta tudo a partir dos zips originais
```

Cada agente, skill e comando tem um nome único no repositório inteiro, então dá para combinar packs sem conflito.

## Como adicionar ou editar

Para avaliar uma fonte nova (zip, repositório ou pasta), abra o Claude Code nesta pasta e peça "avalie esta fonte para o acervo: …". A skill `curar-acervo`, que vive só neste repositório (`.claude/skills/`), coloca a fonte em quarentena, roda `scripts/avaliar.py`, conduz a revisão manual, propõe o que entra e, depois da sua aprovação, faz os passos abaixo. A avaliação também pode ser rodada à mão:

```powershell
python scripts/avaliar.py C:\quarentena\minha-fonte --nome minha-fonte
```

Para um item avulso, à mão:

1. Coloque o arquivo no pack certo (`packs/<pack>/agents/meu-agente.md` ou `packs/<pack>/skills/minha-skill/SKILL.md`). Para um pack novo, crie a pasta e adicione a entrada em `packs.json`.
2. Escreva a `description` no formato que você já usa: **Use para…**, **Entrega…**, **Não use para… (use X)**.
3. Se o item for o melhor para alguma função, inclua-o em `funcoes.json` (como canônico ou alternativa).
4. Rode `python scripts/gerar-catalogo.py` para atualizar o catálogo e as contagens. Ele também acusa nomes de `funcoes.json` que não existem.
5. Reinstale nos projetos com `-Sobrescrever`.

## O que ficou de fora, e por quê

| Fonte | Motivo |
|---|---|
| `claude-code-main` | É o código do próprio Claude Code; os comandos e mods são internos do produto. |
| `gemini-cli-main`, `opencode-dev` | As skills são internas desses repositórios (CI, PRs, testes deles). |
| Skills do Figma (plugin do opencode) | São material da Figma sob os termos de desenvolvedor dela, não sob a licença MIT do opencode. Use o plugin oficial do Figma. |
| Vídeos de referência do `openmotion-presenter-story` | Trechos de vídeos de criadores de conteúdo, fora da licença do OpenMotion. A skill funciona sem eles. |
| `autoresearch-master` | É um projeto de pesquisa de treinamento de modelos, não um agente reutilizável. |
| Arquivos de suporte do ECC (hooks, scripts, docs, configs para outros editores) | Dependem da instalação completa do ECC. Algumas skills e comandos do ECC citam esses scripts; se precisar deles, instale o ECC oficial. |
| `openmotion/library/design/skills` | É uma cópia das skills do Open Design (já incluídas no pack `open-design`). |
| 15 skills repetidas no Open Design | Mesmas skills da Anthropic, do Figma e do ECC; ficou a versão da fonte original (as do Figma saíram, ver acima). Lista em `referencias/colisoes-na-montagem.txt`. |

## Avisos

- **Agentes do agency-agents:** a maioria tem `name` com espaços (ex.: `Research Synthesist`), como no projeto original. Se algum não aparecer no Claude Code, troque o `name` por minúsculas com hífen.
- **Revisões de 14/12/2026:** veja `referencias/LEIA-ME-agentes-revisados-2026-12-14.md` (HR Onboarding segue legislação dos EUA; Data Privacy Officer tem base GDPR/CCPA; validar para CLT e LGPD).
- **Skills de Open Design, OpenMotion e HyperFrames** pressupõem as respectivas ferramentas instaladas.

## Fontes e licenças

| Fonte | Licença |
|---|---|
| [agency-agents](https://github.com/msitarzewski/agency-agents) | MIT |
| [everything-claude-code (ECC)](https://github.com/affaan-m/everything-claude-code) | MIT (a skill `osint-investigation` é CC BY-SA 4.0) |
| [anthropics/skills](https://github.com/anthropics/skills) | Apache 2.0 (ver `LICENSE.txt` de cada skill) |
| [HyperFrames](https://github.com/heygen-com/hyperframes) | Apache 2.0 |
| Open Design | Apache 2.0 (várias skills internas têm licença MIT própria, preservada na pasta de cada uma) |
| OpenMotion | Apache 2.0 |
| [Agent-Reach](https://github.com/Panniantong/Agent-Reach) | MIT |
| Packs `conteudo` e `influenciador-ia` | material de terceiros com redistribuição permitida, traduzido para o português |
| Pack `sistema`, `produtos-digitais`, scripts, instalador, mapa de funções e documentação | MIT (ver [LICENSE](LICENSE)) |

As licenças completas estão em `licencas/` e o detalhamento por pack em [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Licença

O código e a documentação próprios deste repositório estão sob a licença MIT ([LICENSE](LICENSE)). Cada pack em `packs/` mantém a licença da sua fonte original; nada aqui muda essas licenças.
