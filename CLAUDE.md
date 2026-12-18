# CLAUDE.md

Repositório-catálogo de agentes, skills, comandos e regras do Claude Code, distribuídos por packs e instalados em outros projetos com `instalar.ps1`.

## Regras do repositório

- Para avaliar uma fonte nova ou reavaliar itens, use a skill `curar-acervo` (`.claude/skills/curar-acervo`), que roda `scripts/avaliar.py` e registra a revisão manual em `referencias/ajustes-<rotulo>-<data>.json`. Se o método mudar, atualize o `avaliar.py` no mesmo commit.
- Antes de incluir, substituir ou descartar qualquer item, avalie-o pelo método em `referencias/metodo-avaliacao-agentes-2026-12-16.md` (agentes) e `referencias/metodo-avaliacao-skills-comandos-regras-2026-12-16.md` (skills, comandos, regras e critério de aceite). Nada entra sem aprovação do dono do repositório.
- Cada item vive em exatamente um pack: `packs/<pack>/{agents,skills,commands,rules}`. Nomes de agentes (arquivo), skills (pasta) e comandos (arquivo) são únicos no repositório inteiro. Antes de adicionar, procure o nome em `CATALOGO.md`.
- Depois de adicionar, remover ou editar a descrição de qualquer item, rode `python scripts/gerar-catalogo.py`. Não edite `CATALOGO.md` à mão; em `packs.json` só edite `descricao`, `fonte` e `grupo`.
- `funcoes.json` é editado à mão: ao incluir, substituir ou remover um item, confira se ele é canônico ou alternativa de alguma função. Trocar um canônico ou marcar `aprovado: true` exige aprovação do dono. O gerador de catálogo falha se o mapa citar um nome inexistente.
- Descrições novas ou revisadas seguem o formato: "Use para… Entrega… Não use para… (use X)", em português.
- Não altere o corpo de agentes e skills de terceiros sem motivo; prefira ajustar só a `description`.
- `scripts/importar-acervo.py` recria o repositório do zero a partir dos zips originais e sobrescreve edições manuais. Use só para reimportar uma versão nova das fontes.
- `instalar.ps1` precisa rodar no Windows PowerShell 5.1: sem `?:`, `??`, `&&`; salve o arquivo em UTF-8 com BOM.
