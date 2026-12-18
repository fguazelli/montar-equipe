"""Monta o repositorio agentes-e-skills a partir dos zips extraidos.

Uso: python -I scripts/importar-acervo.py <dir_com_os_zips_extraidos> <dir_destino_vazio>

Cada zip deve estar extraido numa pasta com o nome do zip. Depois rode scripts/gerar-catalogo.py
e copie README.md, CLAUDE.md, instalar.ps1 e scripts/ do repositorio atual.
"""
import csv
import json
import re
import shutil
import sys
from pathlib import Path

SRC = Path(sys.argv[1])
DST = Path(sys.argv[2])
PACKS = DST / "packs"

AGENCY = SRC / "agency-agents-main" / "agency-agents-main"
REVISED = SRC / "Agentes_revisados_2026-12-14"
ECC = SRC / "ECC-main" / "ECC-main"
ANTH = SRC / "skills-main" / "skills-main" / "skills"
FIGMA = SRC / "opencode-dev" / "opencode-dev" / "packages" / "plugins" / "figma" / "skills"
HYPER = SRC / "hyperframes-main" / "hyperframes-main" / "skills"
OMO = SRC / "openmotion-main" / "openmotion-main"
OD = SRC / "open-design-main" / "open-design-main" / "skills"
REACH = SRC / "Agent-Reach-main" / "Agent-Reach-main" / "agent_reach" / "skill"

IGNORE = shutil.ignore_patterns("node_modules", ".DS_Store", "__pycache__", "*.pyc")

packs_meta = {}      # nome -> dict(descricao, fonte, grupo)
skill_owner = {}     # nome da skill -> pack (unicidade global)
agent_owner = {}     # arquivo do agente -> pack
collisions = []


ACENTOS = {
    "estrategia": "estratégia", "sintese": "síntese", "prospeccao": "prospecção", "portfolio": "portfólio", "autonomos": "autônomos", "Financas": "Finanças", "producao": "produção", "calendario": "calendário", "video": "vídeo",
    "distribuicao": "distribuição", "Nao": "Não", "academicos": "acadêmicos", "Financas": "Finanças",
    "analise": "análise", "Saude": "Saúde", "dominio": "domínio", "clinico": "clínico",
    "Midia": "Mídia", "programatica": "programática", "priorizacao": "priorização",
    "Revisao": "Revisão", "evidencias": "evidências", "prospeccao": "prospecção", "Seguranca": "Segurança",
    "informacao": "informação", "Computacao": "Computação", "negocio": "negócio", "operacoes": "operações",
    "orquestracao": "orquestração", "relatorios": "relatórios", "padroes": "padrões", "concorrencia": "concorrência",
    "migracoes": "migrações", "Video": "Vídeo", "edicao": "edição", "Conteudo": "Conteúdo", "conteudo": "conteúdo",
    "financeiro": "financeiro", "Operacoes": "Operações", "logistica": "logística", "comercio": "comércio",
    "cientificas": "científicas", "avaliacao": "avaliação", "orquestracao,": "orquestração,", "localizacao": "localização",
    "traducao": "tradução", "nicho": "nicho", "verificacao": "verificação", "refatoracao": "refatoração",
    "regras": "regras", "composicoes": "composições", "direcao": "direção", "Leitura": "Leitura",
    "atencao": "atenção", "Agentes": "Agentes", "producao,": "produção,", "Gestao": "Gestão", "gestao": "gestão",
    "Especialistas": "Especialistas", "atas": "atas", "Engenharia": "Engenharia", "UX/UI,": "UX/UI,",
    "Itens": "Itens", "diversos": "diversos", "Bancos": "Bancos", "visto": "visto", "comuns": "comuns",
    "Requer": "Requer", "papel": "papel", "dezenas": "dezenas", "estilos": "estilos", "previsao": "previsão",
    "pesquisa": "pesquisa", "geografica": "geográfica", "Pesquisa": "Pesquisa",
}


def acentuar(texto):
    return re.sub(r"[A-Za-z]+", lambda m: ACENTOS.get(m.group(0), m.group(0)), texto)


def pack(name, desc, fonte, grupo):
    desc = acentuar(desc)
    if name not in packs_meta:
        packs_meta[name] = {"descricao": desc, "fonte": fonte, "grupo": grupo}
    return PACKS / name


def add_skill(pack_name, src_dir: Path, skill_name=None):
    skill_name = skill_name or src_dir.name
    if skill_name in skill_owner:
        collisions.append(f"skill '{skill_name}' de {pack_name} ignorada (ja existe em {skill_owner[skill_name]})")
        return
    skill_owner[skill_name] = pack_name
    shutil.copytree(src_dir, PACKS / pack_name / "skills" / skill_name, ignore=IGNORE)


def add_agent(pack_name, src_file: Path, overwrite=False):
    key = src_file.name
    if key in agent_owner and not overwrite:
        collisions.append(f"agente '{key}' de {pack_name} ignorado (ja existe em {agent_owner[key]})")
        return
    agent_owner[key] = pack_name
    d = PACKS / pack_name / "agents"
    d.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src_file, d / key)


def add_file(pack_name, sub, src_file: Path, rel=None):
    target = PACKS / pack_name / sub / (rel or src_file.name)
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src_file, target)


# ---------------------------------------------------------------- Anthropic
pack("anthropic", "Skills oficiais da Anthropic: documentos (docx, pdf, pptx, xlsx), skill-creator, mcp-builder, frontend-design, testes web e outras.", "anthropics/skills", "skills")
for d in sorted(ANTH.iterdir()):
    if (d / "SKILL.md").exists():
        add_skill("anthropic", d)

# ------------------------------------------------- Packs de conteudo (2 skills)
def convert_content_pack(folder: Path, skill_name: str, titulo: str, desc: str):
    desc = acentuar(desc)
    md = next(folder.rglob("*skill-pack.md"))
    index_csv = next(folder.rglob("*skill-index.csv"))
    plan_csv = next(folder.rglob("*30-day-plan.csv"))
    text = md.read_text(encoding="utf-8")
    parts = re.split(r"(?m)^## ", text)
    preamble = parts[0]
    sections = ["## " + p for p in parts[1:]]
    head = [s for s in sections if s.startswith("## The role instructions") or s.startswith("## The Brand Context file")]
    areas = [s for s in sections if s not in head]

    out = PACKS / "conteudo" / "skills" / skill_name
    ref = out / "references"
    ref.mkdir(parents=True, exist_ok=True)

    rows = list(csv.DictReader(index_csv.open(encoding="utf-8")))
    files = []
    for i, sec in enumerate(areas, 1):
        title = sec.splitlines()[0][3:].strip()
        slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
        fname = f"{i:02d}-{slug}.md"
        (ref / fname).write_text(sec, encoding="utf-8")
        files.append((title, fname))
    shutil.copy2(index_csv, ref / "indice-skills.csv")
    shutil.copy2(plan_csv, ref / "plano-30-dias.csv")

    prefix_to_file = {}
    for title, fname in files:
        sec = (ref / fname).read_text(encoding="utf-8")
        for m in re.finditer(r"(?m)^### ([A-Z]{2})-\d\d ", sec):
            prefix_to_file.setdefault(m.group(1), fname)

    table = ["| ID | Skill | Area | Quando usar | Arquivo |", "|---|---|---|---|---|"]
    for r in rows:
        pfx = r["ID"].split("-")[0]
        when = r["When to use it"].replace("|", "/")
        table.append(f"| {r['ID']} | {r['Skill']} | {r['Responsibility']} | {when} | references/{prefix_to_file.get(pfx, '?')} |")

    area_list = "\n".join(f"- `references/{f}` — {t}" for t, f in files)
    body = f"""---
name: {skill_name}
description: "{desc}"
---

# {titulo}

Pack com 150 sub-skills numeradas (ex.: `{rows[0]['ID']} {rows[0]['Skill']}`). O texto original está em inglês britânico e usa uma marca fictícia nos exemplos.

## Como usar esta skill

1. Leia as instruções de papel (role instructions) e o modelo de Brand Context abaixo. Elas valem para todas as sub-skills.
2. Se o usuário ainda não forneceu o Brand Context, peça antes de executar qualquer sub-skill.
3. Identifique a sub-skill pedida (por ID ou nome) na tabela de índice e leia **somente** a seção correspondente no arquivo indicado em `references/`.
4. Siga o formato de entrada e saída da sub-skill e termine indicando a próxima sub-skill sugerida (coluna "Hands off to" em `references/indice-skills.csv`).
5. Responda no idioma do usuário (português, se ele escrever em português), mantendo a estrutura da sub-skill.
6. Para um plano de início, use `references/plano-30-dias.csv` e a seção "Your first 30 days".

## Arquivos de referência

{area_list}
- `references/indice-skills.csv` — índice completo com "Hands off to"
- `references/plano-30-dias.csv` — plano de 30 dias

{''.join(head)}
## Índice das sub-skills

{chr(10).join(table)}
"""
    (out / "SKILL.md").write_text(body, encoding="utf-8")
    skill_owner[skill_name] = "conteudo"


pack("conteudo", "Head of Content e Social Media Manager: 2 skills de papel, cada uma com 150 sub-skills (estrategia, calendario, video curto, copy, creators, analytics).", "packs Claude Head of Content / Social Media Manager", "skills")
convert_content_pack(SRC / "claude-head-of-content-pack", "head-of-content", "Claude Head of Content",
                     "Use para estrategia e producao de conteudo de uma marca ou app: pilares, calendario editorial, roteiros de video curto, textos longos, creators/UGC, marca, distribuicao, comunidade e analytics (150 sub-skills com ID, ex. CS-04). Nao use para operar redes sociais canal a canal (use social-media-manager).")
convert_content_pack(SRC / "claude-social-media-manager-pack", "social-media-manager", "Claude Social Media Manager",
                     "Use para gerir redes sociais de uma marca: estrategia social, calendario, Instagram, TikTok, LinkedIn, YouTube/Facebook, legendas, collabs, comunidade/DMs e relatorios (150 sub-skills com ID). Nao use para estrategia editorial ampla, blog ou newsletter (use head-of-content).")

# ------------------------------------------------------------- Agency agents
AGENCY_DESC = {
    "academic": "Agentes academicos (pesquisa, escrita e ensino).",
    "design": "Design de produto, UX/UI, marca e visual.",
    "engineering": "Engenharia de software: frontend, backend, DevOps, dados, IA, mobile, arquitetura.",
    "finance": "Financas, contabilidade e analise financeira.",
    "game-development": "Desenvolvimento de jogos (Unity, Unreal, Godot, Roblox, Blender).",
    "gis": "Geoprocessamento e sistemas de informacao geografica.",
    "healthcare": "Saude e dominio clinico.",
    "marketing": "Marketing, conteudo, social, SEO, PR e growth.",
    "paid-media": "Midia paga: Google Ads, Meta Ads, programatica.",
    "product": "Gestao de produto, pesquisa e priorizacao.",
    "project-management": "Gestao de projetos, portfolio, atas e acompanhamento.",
    "research": "Revisao de literatura e sintese de evidencias.",
    "sales": "Vendas, prospeccao, propostas e CRM.",
    "security": "Seguranca da informacao, AppSec, threat modeling.",
    "spatial-computing": "Computacao espacial, XR, visionOS.",
    "specialized": "Especialistas de negocio: estrategia, RH, operacoes, compliance, chief of staff, orquestracao.",
    "support": "Suporte, atendimento, analytics e relatorios executivos.",
    "testing": "QA, testes e qualidade.",
}
revised = {f.name: f for f in REVISED.glob("*.md") if f.name != "LEIA-ME.md"}
for div in sorted(AGENCY_DESC):
    pname = f"agency-{div}"
    pack(pname, AGENCY_DESC[div], "msitarzewski/agency-agents (+ revisoes 14/12/2026)", "agentes")
    for f in sorted((AGENCY / div).rglob("*.md")):
        if f.read_text(encoding="utf-8", errors="ignore").startswith("---"):
            add_agent(pname, revised.get(f.name, f))
# agente novo revisado
add_agent("agency-project-management", revised["transformation-portfolio-manager.md"])
(DST / "referencias").mkdir(parents=True, exist_ok=True)
shutil.copy2(REVISED / "LEIA-ME.md", DST / "referencias" / "LEIA-ME-agentes-revisados-2026-12-14.md")
shutil.copytree(AGENCY / "strategy", DST / "referencias" / "agency-nexus-strategy", ignore=IGNORE)

# -------------------------------------------------------------------- ECC
ECC_PACKS = [
    # (pack, descricao, regex aplicado a nomes de skills/agentes/comandos, regras)
    ("ecc-python", "Python, Django, FastAPI, PyTorch: padroes, testes, revisores e resolvedores de build.",
     r"^(python|django|fastapi|pytorch|generating-python)", ["python"]),
    ("ecc-javascript", "TypeScript, React, Next.js, Vue/Nuxt, Angular, Vite, Bun, NestJS, React Native.",
     r"^(typescript|react|vue|nuxt|nextjs|angular|vite|bun-|nestjs|ui-to-vue|frontend-patterns|frontend-a11y)", ["typescript", "react", "react-native", "vue", "nuxt", "angular", "web"]),
    ("ecc-jvm", "Java, Spring Boot, JPA, Quarkus, MyBatis, Kotlin, Android e Compose.",
     r"^(java|gradle|springboot|jpa-|quarkus|mybatis|kotlin|android|compose-multiplatform|tinystruct)", ["java", "kotlin"]),
    ("ecc-go", "Go: padroes, testes, revisor e resolvedor de build.", r"^(golang|go-)", ["golang"]),
    ("ecc-rust", "Rust: padroes, testes, revisor e resolvedor de build.", r"^rust", ["rust"]),
    ("ecc-cpp", "C++: padroes, testes, revisor e resolvedor de build.", r"^cpp", ["cpp"]),
    ("ecc-dotnet", "C#, F# e .NET.", r"^(csharp|fsharp|dotnet)", ["csharp", "fsharp"]),
    ("ecc-php", "PHP e Laravel.", r"^(php|laravel)", ["php"]),
    ("ecc-ruby", "Ruby e Rails.", r"^(ruby|rails)", ["ruby"]),
    ("ecc-perl", "Perl.", r"^perl", ["perl"]),
    ("ecc-apple", "Swift, SwiftUI, concorrencia, Foundation Models e design iOS.", r"^(swift|foundation-models|liquid-glass|ios-)", ["swift"]),
    ("ecc-flutter", "Dart, Flutter e HarmonyOS/ArkTS.", r"^(dart|flutter|harmonyos)", ["dart", "arkts"]),
    ("ecc-gamedev", "Godot e GDScript.", r"^(godot|gdscript)", []),
    ("ecc-dados", "Bancos de dados: Postgres, MySQL, Redis, ClickHouse, Prisma, migracoes.",
     r"^(postgres|mysql|redis|clickhouse|prisma|database)", []),
    ("ecc-infra", "Docker, Kubernetes, Terraform, deploy, homelab e redes.",
     r"^(docker|kubernetes|terraform|deployment|homelab|network|netmiko|cisco|canary|uncloud|flox)", []),
    ("ecc-web3", "Cripto/web3: x402, DeFi, EVM, mercados de previsao.",
     r"^(agent-payment-x402|roundhouse|defi|evm|nodejs-keccak|prediction-market|llm-trading)", []),
    ("ecc-saude", "Saude: EMR, CDSS, PHI/HIPAA.", r"^(healthcare|hipaa)", []),
    ("ecc-midia", "Video e motion: Remotion, Manim, edicao, fal.ai, VideoDB, slides.",
     r"^(manim|remotion|video|fal-ai|motion-|tasteforge|blender|frontend-slides|ui-demo)", []),
    ("ecc-negocios", "Conteudo, marketing, SEO, social, investidores, leads, e-mail, financeiro e contratos.",
     r"^(article-writing|brand-|content-engine|crosspost|marketing|seo|short-video|social-|x-api|investor|lead-|market-research|competitive|growth-log|email-ops|messages-ops|google-workspace|customer-billing|finance-billing|master-agreement|esign|product-lens|product-capability|connections-optimizer|chief-of-staff|mailtrap)", []),
    ("ecc-operacoes", "Operacoes e supply chain: logistica, estoque, producao, qualidade, compras de energia, comercio exterior.",
     r"^(carrier|customs|energy|inventory|logistics|production-scheduling|quality-nonconformance|returns-reverse)", []),
    ("ecc-pesquisa", "Pesquisa: deep research, Exa, bases cientificas (PubMed, OpenAlex, USPTO), OSINT.",
     r"^(deep-research|exa-search|research-ops|scientific|osint|documentation-lookup|docs-lookup)", []),
    ("ecc-agentes-ia", "Engenharia de agentes e LLMs: harness, avaliacao, loops autonomos, orquestracao, custo de tokens, prompts, RAG, ML.",
     r"^(agent-|agentic|ai-|autonomous|continuous|council|cost-aware|eval-harness|gan-|llm|mle|ml-|prompt-|recsys|regex-vs-llm|iterative-retrieval|team-|token-|context-budget|deepseek|hermes|nanoclaw|openclaw|enterprise-agent|dynamic-workflow|santa-method|loop-|ito-|skill-|rules-distill|hookify|mcp-|orch-|plan-orchestrate|ralphinho|devfleet|dmux|parallel-execution|unified-memory|strategic-compact|harness|rag-|conversation-analyzer|nasiko|leanrea|ck$|ecc-|configure-ecc|plankton|platform-factory|agentic-os|self-)", []),
    ("ecc-extras", "Itens de nicho: localizacao (bengali, yoruba), traducao de documentos de visto, assuntos diversos.",
     r"^(bengali|yoruba|visa-doc)", []),
]
ECC_CORE = ("ecc-core", "Base de engenharia (ECC): planner, architect, code-reviewer, security-reviewer, TDD, refatoracao, verificacao, git, API design, comandos e regras comuns.")
compiled = [(p, re.compile(rx)) for p, _, rx, _ in ECC_PACKS]


def ecc_pack_for(name):
    for p, rx in compiled:
        if rx.search(name):
            return p
    return ECC_CORE[0]


for p, desc, _, _ in ECC_PACKS:
    pack(p, desc, "affaan-m/everything-claude-code (ECC)", "ecc")
pack(ECC_CORE[0], ECC_CORE[1], "affaan-m/everything-claude-code (ECC)", "ecc")

for d in sorted((ECC / "skills").iterdir()):
    if (d / "SKILL.md").exists():
        add_skill(ecc_pack_for(d.name), d)
for f in sorted((ECC / "agents").glob("*.md")):
    add_agent(ecc_pack_for(f.stem), f)
for f in sorted((ECC / "commands").glob("*.md")):
    add_file(ecc_pack_for(f.stem), "commands", f)
rules_map = {r: p for p, _, _, rules in ECC_PACKS for r in rules}
for d in sorted((ECC / "rules").iterdir()):
    if d.is_dir():
        p = rules_map.get(d.name, ECC_CORE[0])
        shutil.copytree(d, PACKS / p / "rules" / d.name, ignore=IGNORE)

# ------------------------------------------------------- Design / video packs
pack("figma", "Skills para o MCP do Figma: design-to-code, gerar design/diagramas/bibliotecas, FigJam, slides, motion, Code Connect.", "sst/opencode (plugin figma)", "skills")
for d in sorted(FIGMA.iterdir()):
    if (d / "SKILL.md").exists():
        add_skill("figma", d)

pack("hyperframes", "HyperFrames: video a partir de HTML/composicoes, CLI, registry, Remotion->HyperFrames, legendas, slideshow.", "heygen-com/hyperframes", "skills")
for sk in sorted(HYPER.rglob("SKILL.md")):
    add_skill("hyperframes", sk.parent)

pack("open-design", "Open Design: decks, posters, landing pages, brand kits, design reviews, templates de video e dezenas de estilos visuais.", "open-design", "skills")
for d in sorted(OD.iterdir()):
    if (d / "SKILL.md").exists():
        add_skill("open-design", d)

# library/design/skills do OpenMotion e uma copia das skills do Open Design: nao duplicar
pack("openmotion", "OpenMotion: direcao, producao e templates de motion design e video.", "openmotion", "skills")
for base in [OMO / "skills", OMO / "library" / "skills"]:
    for d in sorted(base.iterdir()):
        if (d / "SKILL.md").exists():
            add_skill("openmotion", d)

pack("agent-reach", "Agent Reach: leitura de conteudo em plataformas (X, Reddit, YouTube, Bilibili, Xiaohongshu, LinkedIn...). Requer instalar a CLI agent-reach.", "Panniantong/Agent-Reach", "skills")
add_skill("agent-reach", REACH, "agent-reach")

# ------------------------------------------------------------- Licencas
lic = DST / "licencas"
lic.mkdir(exist_ok=True)
for name, path in [
    ("agency-agents-MIT.txt", AGENCY / "LICENSE"),
    ("ecc-MIT.txt", ECC / "LICENSE"),
    ("anthropic-skills-Apache-2.0.txt", ANTH / "docx" / "LICENSE.txt"),
    ("opencode-MIT.txt", SRC / "opencode-dev" / "opencode-dev" / "LICENSE"),
    ("hyperframes-Apache-2.0.txt", SRC / "hyperframes-main" / "hyperframes-main" / "LICENSE"),
    ("open-design-Apache-2.0.txt", SRC / "open-design-main" / "open-design-main" / "LICENSE"),
    ("openmotion-LICENSE.txt", OMO / "LICENSE"),
    ("agent-reach-MIT.txt", SRC / "Agent-Reach-main" / "Agent-Reach-main" / "LICENSE"),
]:
    shutil.copy2(path, lic / name)

# ------------------------------------------------------------- packs.json
summary = {}
for p, meta in sorted(packs_meta.items()):
    root = PACKS / p
    counts = {
        "agents": len(list((root / "agents").glob("*.md"))) if (root / "agents").exists() else 0,
        "skills": len([d for d in (root / "skills").iterdir()]) if (root / "skills").exists() else 0,
        "commands": len(list((root / "commands").glob("*.md"))) if (root / "commands").exists() else 0,
        "rules": len(list((root / "rules").rglob("*.md"))) if (root / "rules").exists() else 0,
    }
    summary[p] = {**meta, **counts}
(DST / "packs.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
(DST / "referencias" / "colisoes-na-montagem.txt").write_text("\n".join(collisions) + "\n", encoding="utf-8")

for p, s in summary.items():
    print(f"{p:28} ag={s['agents']:3} sk={s['skills']:3} cmd={s['commands']:3} rules={s['rules']:3}")
print("colisoes:", len(collisions))
