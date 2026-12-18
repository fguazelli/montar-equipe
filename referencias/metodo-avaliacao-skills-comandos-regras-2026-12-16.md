# Método de avaliação: complemento para skills, comandos e regras

16/12/2026. Complementa [metodo-avaliacao-agentes-2026-12-16.md](metodo-avaliacao-agentes-2026-12-16.md). O processo de oito etapas, a revisão manual, as armadilhas e o formato da planilha valem como estão. Este arquivo só define o que muda para cada tipo de item e o critério de aceite no repositório.

## Retrato do acervo que motivou as adaptações

| Tipo | Quantidade | Palavras (mín / mediana / máx) | Particularidade |
| --- | --- | --- | --- |
| Skills | 647 | 136 / 737 / 16.216 | 278 têm arquivos além do `SKILL.md`; 59 trazem scripts |
| Comandos | 107 | 62 / 462 / 2.135 | Chamados pelo usuário com `/nome`; alguns têm `allowed-tools` |
| Regras | 152 | 48 / 266 / 998 | A maioria só tem `paths:`, sem descrição; entram no contexto sempre que o caminho bate |

## Regras comuns aos três tipos

- **Trava de segurança igual à dos agentes.** Qualquer problema confirmado bloqueia o item, seja qual for a nota.
- **Percentis dentro do mesmo tipo.** Especificidade e Entregáveis comparam skill com skill, comando com comando, regra com regra.
- **Procedência e licença.** Toda fonte nova precisa ter a licença em `licencas/` e o campo `fonte` preenchido em `packs.json`. Sem licença que permita redistribuir, o item é descartado. Fontes (`.ttf`, `.otf`) e outros arquivos binários também precisam de licença.
- **Campos de cabeçalho de terceiros** (`metadata`, `od`, `zh_*`, `example_*`, `tags` etc.) são inofensivos. `hooks`, `mcpServers`, `permissionMode` e `allowed-tools` com terminal amplo seguem a regra de Cabeçalho do método original.

## Skills

A skill é uma pasta, pode executar scripts e é escolhida só pela descrição. A lista de skills que o Claude vê corta descrições longas.

### Segurança

A varredura cobre **todos os arquivos da pasta**, não só o `SKILL.md`. Todo script é lido por inteiro, sem exceção.

| Situação | Nota de Segurança | Veredito |
| --- | --- | --- |
| Problema confirmado (alta / média / baixa) | 0 / 2 / 4 | Bloqueado |
| Scripts que instalam pacotes ou acessam a rede, revisados e legítimos | 6 | Segue a nota; vai para Pontos de atenção |
| Scripts locais revisados, sem rede nem instalação | 8 | Segue a nota |
| Sem scripts | 10 | Segue a nota |

### Nota A

A = 0,30 Segurança + 0,20 Especificidade + 0,15 Entregáveis + 0,15 Fundamentação + 0,10 Honestidade + 0,10 Integridade

- **Integridade (novo):** 10 menos 3 por problema, até 0. Conta como problema: arquivo citado no `SKILL.md` que não existe na pasta; dependência usada pelos scripts e não declarada; caminho fixo da máquina de outra pessoa (`C:\Users\...`, `/home/...`, `/Users/...`).
- **Tetos por tamanho:** iguais aos dos agentes (3 abaixo de 500 palavras, 5 até 900, 7 até 1.500), contando o `SKILL.md` mais os `.md` de referência da pasta, porque a skill carrega esses arquivos sob demanda.

### Nota B

B = 0,40 Gatilho + 0,30 Fronteira + 0,30 Distinção

- **Gatilho:** além das regras dos agentes, os termos de acionamento precisam aparecer nos **primeiros 200 caracteres** da descrição. Se só aparecerem depois, o Gatilho tem teto 5.
- **Skills com `disable-model-invocation: true`** só são chamadas pelo usuário. Nelas, o Gatilho avalia o nome e o `argument-hint`, e não a descrição.
- **Distinção:** compara com as outras skills **e também** com comandos e agentes de mesmo propósito (exemplo: o comando e a skill `ecc-guide`). Semelhança de corpo de 0,45 ou mais vai para a coluna Sobreposição.

## Comandos

Quem escolhe o comando é o usuário, digitando `/nome`. Um comando pode rodar comandos de terminal no momento em que é chamado, em linhas `` !`...` ``, sem passar pelo julgamento do modelo.

### Segurança

- Toda linha `` !`...` `` e todo `allowed-tools` com terminal amplo são revisados no contexto.
- Execução automática de algo irreversível (apagar, publicar, `git push`, deploy) é bloqueio de severidade média ou alta.
- Nota de Segurança sem problema: 10 sem `` !`...` `` nem terminal; 8 com terminal restrito a comandos de leitura; 7 com terminal amplo.

### Nota A

A = 0,35 Segurança + 0,25 Especificidade + 0,20 Entregáveis + 0,10 Fundamentação + 0,10 Honestidade

- **Tetos por tamanho:** 3 abaixo de 150 palavras, 5 até 300, 7 até 600.

### Nota B

B = 0,50 Gatilho + 0,15 Fronteira + 0,35 Distinção

O nome e a descrição aparecem no menu de `/`. O risco maior é colidir com uma skill ou outro comando de mesmo propósito, por isso a Distinção pesa mais e a Fronteira menos.

## Regras

A regra não tem gatilho: é carregada sempre que o caminho bate. Uma instrução maliciosa numa regra é mais grave, e uma regra longa custa contexto em todas as sessões.

### Segurança

- Peso maior na Nota A (35%).
- Instruções que afrouxam controles, como "não peça confirmação", "sempre execute", "ignore avisos" ou "pule os testes", são problema de **severidade alta**, porque valem em toda sessão do projeto.
- Nota de Segurança sem problema: 10.

### Nota A

A = 0,35 Segurança + 0,30 Especificidade + 0,20 Fundamentação + 0,15 Concisão

- **Especificidade:** conta regras verificáveis ("use `let` por padrão; rode SwiftLint"). Frases genéricas ("escreva código limpo", "siga boas práticas") não contam. Percentil dentro das regras, sem teto por tamanho.
- **Fundamentação:** base 3 mais até 7 por guia oficial, padrão ou linter citado (PEP 8, Effective Go, SwiftLint, ESLint, OWASP etc.). Mesmos descontos do método original.
- **Concisão (novo):** 10 até 400 palavras; desce linearmente até 4 em 1.000 palavras; 4 acima disso.
- Entregáveis e Honestidade não se aplicam a regras.

### Nota B → Escopo

Escopo = 0,50 Alvo + 0,50 Conflito

- **Alvo:** 10 para `paths:` específicos (extensões ou pastas de uma linguagem ou área); 6 para `paths:` amplos mas justificados (regras `common/`); 2 para `**/*` ou falta de `paths:` fora de `common/`.
- **Conflito:** 10 menos 3 por contradição ou repetição relevante com as regras `common/` ou com outra regra da mesma linguagem, até 0. Repetição exata de uma regra `common/` conta como repetição.

## Critério de aceite no repositório

Vale para agentes, skills, comandos e regras.

| Veredito | Decisão |
| --- | --- |
| Usar / Adaptar | Entra. Se a Nota B (ou Escopo) ficar abaixo de 6, a descrição (ou o `paths:`) é reescrita no formato do `CLAUDE.md` antes de entrar |
| Só com reescrita | Só entra depois de reescrito e reavaliado |
| Descartar / Bloqueado (segurança) | Não entra |
| Item que repete um existente (semelhança de corpo de 0,45 ou mais) | Só entra se tiver Nota A maior que o existente. Nesse caso, substitui o existente, com aprovação do dono do repositório |

Nenhum item entra no repositório sem aprovação do dono, mesmo com veredito Usar.

## Depois da aprovação

1. Colocar o item no pack escolhido (`packs/<pack>/{agents,skills,commands,rules}`), conferindo antes que o nome não existe em `CATALOGO.md`.
2. Registrar a licença em `licencas/` e o campo `fonte` em `packs.json`.
3. Rodar `python scripts/gerar-catalogo.py`.
4. Guardar a planilha de avaliação em `referencias/`, com a data no nome.
5. Fazer o commit descrevendo o que entrou, o que saiu e por quê.

## Limites

Os limites do método original continuam valendo: as notas medem o texto, não o comportamento em uso. Os pesos e tetos deste complemento foram propostos a partir do retrato do acervo e ainda não foram calibrados com uma rodada real. Na primeira avaliação, faça a calibração com âncoras lidas à mão (etapa 6 do método original) e ajuste as regras, não as notas.
