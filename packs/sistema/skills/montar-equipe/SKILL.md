---
name: montar-equipe
description: "Use no início de um projeto, ou quando o objetivo mudar, para escolher e instalar no projeto os agentes, skills, comandos e regras do repositório central agentes-e-skills. Entrega uma proposta enxuta com o motivo de cada item, instala o que o usuário aprovar e registra a equipe no CLAUDE.md do projeto. Também revisa uma equipe já instalada (o que tirar, o que falta). Não use para criar um agente ou skill novo (use skill-creator) nem para executar o trabalho do projeto."
---

# Montar equipe

Escolhe, entre os mais de mil itens do repositório central, o conjunto mínimo que atende ao objetivo do projeto, instala esse conjunto em `<projeto>/.claude` e documenta a escolha.

Princípio: **poucos itens bem escolhidos funcionam melhor do que muitos.** O Claude decide qual agente ou skill usar pela descrição, e todas as descrições instaladas ocupam contexto. Itens parecidos competem entre si e levam a escolhas erradas.

A escolha parte das **funções** de que o projeto precisa, não dos packs: o repositório junta várias fontes, e a mesma função aparece em mais de uma (por exemplo, `code-reviewer` do ECC e `engineering-code-reviewer` do agency-agents). O arquivo `funcoes.json` do repositório diz, para cada função, qual é o item canônico e quando usar cada alternativa.

## Onde está o repositório

O caminho na variável de ambiente `AGENTES_SKILLS_REPO` ou, se ela não existir, `C:\Projetos\agentes-e-skills`. Se nenhum dos dois existir, pergunte o caminho ao usuário, use-o nesta sessão (defina `AGENTES_SKILLS_REPO` antes de rodar o script) e sugira que ele defina a variável de forma permanente.

Para consultar, use o script desta skill, que lê só o que for pedido (`<skill>` é a pasta desta skill):

```
python <skill>/scripts/consultar.py funcoes                 # mapa inteiro de funções
python <skill>/scripts/consultar.py funcoes seguranca       # só as funções que citam o termo
python <skill>/scripts/consultar.py buscar onboarding       # busca livre, ordenada, até 30 resultados
python <skill>/scripts/consultar.py itens ecc-core ecc-python
python <skill>/scripts/consultar.py packs
python <skill>/scripts/consultar.py instalados <dir_do_projeto>
```

Não leia o `CATALOGO.md` inteiro: ele é grande. Se precisar, use Grep nele.

## Fluxo

### 1. Entender o objetivo

Confirme o que já se sabe e pergunte só o que faltar, numa única pergunta:

- o objetivo do projeto e os entregáveis (código, documentos, conteúdo, análise…);
- a stack, se houver código (linguagens, frameworks, banco, infra);
- o domínio e as restrições (ex.: LGPD, CLT, saúde, público-alvo);
- o diretório do projeto (padrão: o diretório de trabalho atual).

Leia também o `CLAUDE.md` e o README do projeto, se existirem, e rode `consultar.py instalados` para ver o que já está lá.

### 2. Listar as funções e buscar no mapa

Transforme o objetivo numa lista curta de **funções** (normalmente de 5 a 10), cada uma ligada a um trabalho real do projeto. Exemplo para uma API em FastAPI com dados de clientes: planejamento, stack-linguagem (fastapi), banco-de-dados (postgres), testes, seguranca-codigo, privacidade-compliance, documentacao-tecnica.

Depois rode `consultar.py funcoes` (ou `funcoes <termo>` para cada função) e, para cada função:

1. Use o **canônico**. Quando houver **variantes**, pegue só a da stack do projeto.
2. Troque por uma **alternativa** apenas quando o "quando" dela descrever o projeto melhor que o canônico. Nunca instale o canônico e uma alternativa que diz "não usar junto".
3. Funções marcadas "(rascunho)" ainda não foram revisadas pelo dono do repositório: use, mas cite isso nas Premissas da proposta.

Só para as funções que o mapa não cobre, use `consultar.py buscar <termo>`, de preferência com termos em inglês, porque a maioria das descrições está em inglês. Se precisar ver um pack inteiro, use `consultar.py itens <pack>`. Packs muito grandes (`open-design`, `openmotion`, `ecc-agentes-ia`, `ecc-core`) servem para escolher itens, nunca para instalar inteiros.

Quando uma função se repetir em vários projetos e não estiver no mapa, sugira ao usuário incluí-la em `funcoes.json`.

### 3. Montar a proposta

Limites padrão (só ultrapasse com justificativa explícita):

- **até 8 agentes**: um por função; nunca dois agentes que fazem a mesma coisa;
- **até 15 skills**;
- **comandos**: só os que o usuário vai digitar de fato;
- **regras**: só as das linguagens usadas no projeto (`rules/common` sempre que houver código).

Critérios de escolha:

- O mapa de funções vem antes de qualquer outro critério. Fora dele, entre itens parecidos, prefira o que tem descrição revisada ("Use para… / Não use para…").
- Entre agente e skill para a mesma necessidade: **agente** quando a tarefa é isolável e gera muito material intermediário (revisão, pesquisa, análise); **skill** quando é um método ou formato a seguir na conversa principal.
- Os agentes `agency-*` seguem a realidade dos EUA em temas legais e de RH; sinalize quando o projeto for no Brasil.
- Skills de `open-design`, `openmotion`, `hyperframes` e `agent-reach` exigem as ferramentas correspondentes instaladas: avise antes de propor.
- Não proponha o que já está instalado; aponte o que está instalado e não serve mais.
- Confira o perfil global (`~/.claude/agents` e `~/.claude/skills`): o que está lá entra em todos os projetos e compete com a equipe. Se houver muitos itens globais que se sobrepõem à equipe proposta, avise o usuário e sugira tirá-los do global.
- Não instale o que já está ativo na sessão por plugin ou no perfil global (aparece na lista de skills disponíveis): a cópia duplicaria a descrição. Cite o item na tabela como "já ativo (plugin)" quando ele fizer parte da equipe. É o caso do pack `influenciador-ia`.
- Quando um comando e uma skill têm o mesmo nome, `-Itens` instala os dois. Se o comando chamar um agente que não está na equipe, apague o comando depois de instalar.

Apresente a proposta assim e **pare para o usuário aprovar ou ajustar**:

| Função | Tipo | Item | Pack | Para quê neste projeto |
|---|---|---|---|---|

Em seguida: "Considerados e deixados de fora", com uma linha de motivo para cada, e "Premissas", se houver.

### 4. Instalar o que foi aprovado

Com a lista aprovada, no PowerShell:

```
& "<repo>\instalar.ps1" -Itens item1,item2,regras-ou-pack -Destino "<projeto>"
```

- Use `-Itens` com os nomes da proposta. Use `-Packs` só quando o usuário aprovar o pack inteiro.
- Regras entram pelo nome `rules/<tema>` em `-Itens`, por exemplo `rules/common,rules/python`.
- Para remover itens que saíram da equipe: apague o arquivo ou a pasta em `<projeto>/.claude/` (ou use `-Remover <pack>` quando o pack inteiro sair).
- Mostre o resultado do instalador. Itens marcados "já existe, mantido" não foram alterados.

### 5. Registrar a equipe no CLAUDE.md do projeto

Crie ou atualize em `<projeto>/CLAUDE.md` a seção entre os marcadores abaixo, substituindo a versão anterior se ela existir. Não altere o resto do arquivo.

```
<!-- equipe:inicio -->
## Equipe de agentes e skills

Objetivo: <uma frase>

| Quando | Use |
|---|---|
| <situação concreta> | agente `<nome>` |
| <situação concreta> | skill `<nome>` |

Gerado pela skill montar-equipe em <data>. Para revisar, peça "revise a equipe".
<!-- equipe:fim -->
```

A coluna "Quando" é o que mais ajuda o Claude a escolher certo: descreva a situação do projeto, não a descrição genérica do item.

### 6. Fechar

Diga ao usuário para abrir uma nova sessão do Claude Code no projeto (os itens só carregam numa sessão nova) e sugira três pedidos reais para testar se o Claude escolhe o agente certo.

## Revisar uma equipe existente

Quando o usuário pedir para revisar a equipe:

1. Rode `consultar.py instalados <projeto>` e leia a seção de equipe do `CLAUDE.md`.
2. Pergunte o que mudou no objetivo e quais pedidos recentes deram errado.
3. Proponha a lista do que entra, do que sai e de quais descrições reescrever, no mesmo formato da etapa 3, e siga as etapas 4 a 6.
