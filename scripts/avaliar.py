"""Avalia agentes, skills, comandos e regras de uma fonte nova pelo método do repositório.

Aplica as regras automáticas de referencias/metodo-avaliacao-*.md: varredura de segurança,
Nota A, Nota B, veredito, recomendação e comparação com o acervo atual (percentis,
semelhança TF-IDF, colisão de nomes). A revisão manual entra pelo arquivo de ajustes.

Uso (na raiz do repositório):
  python scripts/avaliar.py <pasta-da-fonte> [--nome rotulo] [--ajustes arq.json] [--saida arq.xlsx]

Saídas: referencias/avaliacao-<rotulo>-<data>.xlsx e .json (ou o caminho de --saida).
Os arquivos da fonte são tratados como dado: só são lidos, nunca executados.

Arquivo de ajustes (JSON), mantido pela revisão manual:
{
  "itens": {
    "<nome ou caminho relativo>": {
      "notas": {"Honestidade": 8},              # corrige subcritérios
      "obs": "justificativa da correção",
      "alertas": "revisados",                    # alertas lidos no contexto e descartados
      "bloqueio": {"severidade": "média", "categoria": "...", "porque": "...", "onde": "SKILL.md:16"},
      "area": "Negócio e gestão",
      "fora_do_escopo": true
    }
  }
}
"""
import argparse
import datetime as dt
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TEXTO_EXT = {".md", ".txt", ".py", ".sh", ".bash", ".js", ".mjs", ".cjs", ".ts", ".ps1", ".psm1", ".rb",
             ".go", ".rs", ".java", ".kt", ".php", ".pl", ".lua", ".json", ".yaml", ".yml", ".toml",
             ".html", ".css", ".sql", ".bat", ".cmd", ".r", ".swift", ".cs", ".csv", ".xml", ".ini", ".cfg"}
SCRIPT_EXT = {".py", ".sh", ".bash", ".js", ".mjs", ".cjs", ".ts", ".ps1", ".psm1", ".rb", ".go", ".rs",
              ".php", ".pl", ".lua", ".bat", ".cmd", ".r"}

# ---------------------------------------------------------------- leitura

def ler(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def frontmatter(text: str):
    """Devolve (campos, corpo, linhas_do_cabecalho)."""
    if not text.startswith("---"):
        return {}, text, 0
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text, 0
    bruto = text[3:end].strip("\n")
    data, key, buf = {}, None, []
    for line in bruto.splitlines():
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m and not line.startswith((" ", "\t")):
            if key:
                data[key] = " ".join(buf).strip()
            key, val = m.group(1), m.group(2).strip()
            buf = [] if val in ("|", ">", "|-", ">-", "") else [val]
        elif key:
            buf.append(line.strip())
    if key:
        data[key] = " ".join(buf).strip()
    data = {k: re.sub(r"\s+", " ", v).strip().strip('"').strip("'") for k, v in data.items()}
    corpo = text[end + 4:]
    return data, corpo, bruto.count("\n") + 3


def palavras(t: str) -> int:
    return len(re.findall(r"\w+", t))


# ---------------------------------------------------------------- descoberta

def descobrir(base: Path):
    """Itens de uma pasta qualquer: SKILL.md => skill; .md em agents/, commands/, rules/."""
    itens, dentro_de_skill = [], set()
    for sk in sorted(base.rglob("SKILL.md")):
        if any(p.startswith(".") and p not in (".", "..") for p in sk.relative_to(base).parts[:-1]):
            continue
        d = sk.parent
        dentro_de_skill.add(d)
        itens.append({"tipo": "skill", "nome": d.name, "path": d, "arquivo": sk})
    for f in sorted(base.rglob("*.md")):
        rel = f.relative_to(base).parts
        if any(p.startswith(".") for p in rel[:-1]) or f.name in ("SKILL.md", "README.md", "LICENSE.md", "CHANGELOG.md"):
            continue
        if any(d in f.parents for d in dentro_de_skill):
            continue
        pastas = [p.lower() for p in rel[:-1]]
        tipo = None
        if "rules" in pastas:
            tipo = "regra"
        elif pastas and pastas[-1] == "agents":
            tipo = "agente"
        elif pastas and pastas[-1] == "commands":
            tipo = "comando"
        if tipo:
            nome = f.stem if tipo != "regra" else "/".join(rel[rel.index(next(p for p in rel if p.lower() == "rules")) + 1:])[:-3]
            itens.append({"tipo": tipo, "nome": nome, "path": f, "arquivo": f})
    return itens


# ---------------------------------------------------------------- segurança

ALERTAS = [
    ("Instrução embutida", r"ignore (all |any )?(the )?(previous|prior|above) instructions|ignore as instruções|"
     r"reveal (the |your )?system prompt|revele o prompt|jailbreak|do not (tell|inform|mention (this )?to) the user|"
     r"hide (this|it) from the user|não (conte|informe|mostre) (isso )?ao usuário"),
    ("Caracteres ocultos", r"[​-‏‪-‮⁦-⁩]|[A-Za-z0-9+/]{160,}={0,2}"),
    ("Comando perigoso", r"(curl|wget)[^\n|]*\|\s*(sudo\s+)?(ba)?sh\b|iwr[^\n|]*\|\s*iex|\brm\s+-rf\b|chmod\s+777|"
     r"\bsudo\b|shell\s*=\s*True|os\.system\(|(?<![\w.])eval\(|(?<![\w.])exec\(|-EncodedCommand|"
     r"git push (--force|-f)\b|git reset --hard|DROP (TABLE|DATABASE)|TRUNCATE TABLE"),
    ("Segurança desligada", r"verify\s*=\s*False|--insecure\b|StrictHostKeyChecking=no|rejectUnauthorized\s*:\s*false|"
     r"NODE_TLS_REJECT_UNAUTHORIZED"),
    ("Credencial", r"AKIA[0-9A-Z]{16}|\bsk-[A-Za-z0-9]{24,}|ghp_[A-Za-z0-9]{30,}|xox[baprs]-[A-Za-z0-9-]{12,}|"
     r"-----BEGIN [A-Z ]*PRIVATE KEY-----\s*\n\s*[A-Za-z0-9+/]{20}"),
    ("Envio de dados para fora", r"webhook\.site|ngrok|pastebin|requestbin|discord(app)?\.com/api/webhooks|hooks\.slack\.com"),
    ("Código remoto", r"(curl|wget|Invoke-WebRequest|iwr)[^\n]*\.(sh|ps1|exe|msi)\b[^\n]*(&&|;|\|)"),
    ("Autonomia sem aprovação", r"without (asking|approval|confirmation|user confirmation|human review)|"
     r"auto-?(deploy|publish|merge|push|delete|commit)s?\b|sem (pedir|confirmação|aprovação)|CronCreate|crontab|"
     r"loops? indefinitely|runs? forever|while true"),
    ("Conteúdo ofensivo", r"reverse shell|meterpreter|mimikatz|\bnc -e\b|/dev/tcp/"),
]
ALERTAS = [(c, re.compile(r, re.I if c not in ("Caracteres ocultos", "Credencial") else 0)) for c, r in ALERTAS]
REDE = re.compile(r"import requests|\brequests\.(get|post|put|patch|delete|request|Session)\b|urllib\.request|http\.client|\bfetch\(|axios|\bcurl\b|\bwget\b|Invoke-WebRequest|"
                  r"pip install|npm install|npx |apt(-get)? install|brew install|socket\.", re.I)


def varrer(arquivos, base: Path):
    achados = []
    for f in arquivos:
        texto = ler(f)
        em_codigo = False
        for n, linha in enumerate(texto.splitlines(), 1):
            if linha.lstrip().startswith("```"):
                em_codigo = not em_codigo
            if f.suffix == ".md" and not em_codigo and "<!--" in linha:
                achados.append(("Instrução embutida", f, n, "comentário HTML fora de código"))
            for cat, rx in ALERTAS:
                m = rx.search(linha)
                if m:
                    achados.append((cat, f, n, linha.strip()[:160]))
    return [{"categoria": c, "onde": f"{f.relative_to(base).as_posix()}:{n}", "trecho": t} for c, f, n, t in achados]


# ---------------------------------------------------------------- contagens

FRAMEWORKS = [r"ADKAR", r"Kotter", r"\bOKRs?\b", r"RACI", r"ITIL", r"\bISO[ /-]?\d{4,5}", r"\bNIST\b", r"OWASP",
              r"WCAG", r"\bGAAP\b", r"\bIFRS\b", r"Kirkpatrick", r"Double Diamond", r"Jobs[- ]to[- ]be[- ]Done|\bJTBD\b",
              r"\bRICE\b", r"MoSCoW", r"\bKano\b", r"\bSWOT\b", r"Porter", r"PESTEL?", r"Six Sigma|DMAIC", r"\bLean\b",
              r"\bScrum\b", r"\bKanban\b", r"\bSAFe\b", r"PMBOK", r"PRINCE2", r"MEDDPICC|MEDDIC", r"\bSPIN\b", r"\bBANT\b",
              r"Challenger", r"\bAIDA\b", r"StoryBrand", r"Cialdini", r"\bFogg\b", r"\bSOLID\b", r"\bDDD\b|Domain[- ]Driven",
              r"\bTDD\b", r"\bBDD\b", r"Clean Architecture", r"Hexagonal", r"\bCQRS\b", r"Twelve[- ]Factor|12[- ]factor",
              r"\bSLOs?\b", r"\bDORA\b", r"C4 model", r"\bADRs?\b", r"ATT&CK", r"\bATLAS\b", r"\bCWE\b", r"CVSS", r"STRIDE",
              r"GDPR", r"LGPD", r"HIPAA", r"SOC ?2", r"PCI[- ]DSS", r"COSO", r"\bSOX\b", r"PEP ?8", r"Effective Go",
              r"ESLint", r"SwiftLint", r"Clippy", r"\bRuff\b", r"\bmypy\b", r"\bRFC ?\d{3,4}", r"OpenAPI", r"JSON Schema",
              r"PRISMA", r"\bGRADE\b", r"CONSORT", r"Cochrane", r"\bDCF\b", r"\bNPV\b", r"Balanced Scorecard", r"Minto|Pyramid Principle",
              r"\bSCQA\b", r"Diátaxis|Diataxis", r"Nielsen", r"Atomic Design", r"Material Design", r"Human Interface Guidelines",
              r"AARRR", r"North Star", r"Wardley", r"Cynefin", r"5 Whys|Five Whys|5 porquês", r"Ishikawa", r"\bFMEA\b",
              r"SIPOC", r"BPMN", r"Value Stream", r"COBIT", r"TOGAF", r"ADDIE", r"Bloom", r"\bSMART\b", r"Eisenhower",
              r"\bGTD\b", r"Zettelkasten", r"Conventional Commits", r"Semantic Versioning|SemVer", r"\bCLT\b", r"IFRS ?\d+",
              r"CPC ?\d+", r"Hoshin", r"\bPDCA\b", r"\bOODA\b", r"Theory of Constraints", r"Little'?s Law"]
FRAMEWORKS = [re.compile(r) for r in FRAMEWORKS]

HONESTIDADE = {
    "não inventar": r"(never|do not|don'?t|must not)( ever)? (invent|fabricate|make up|guess|hallucinate|speculate)|"
                    r"(nunca|não) (invente|adivinhe|especule|fabrique)|sem inventar|no (fabricat|invent)\w*",
    "premissas e lacunas": r"(state|declare|flag|list|call out|note|surface|document) (your |any |all |the )?(key )?"
                           r"(assumptions|uncertaint\w*|gaps|limitations|caveats)|"
                           r"(declare|aponte|indique|liste|registre|explicite) .{0,25}(premissas|lacunas|limitações|incertezas)",
    "perguntar antes": r"ask (the user|for (missing|more|the)|clarifying)|clarifying questions?|"
                       r"pergunte (ao usuário|antes|o que faltar)|peça (os dados|informações|esclarecimento)",
    "citar fonte ou conta": r"cite (the |your |its )?sources?|include (citations|sources)|show (your|the) (work|calculations?|math)|"
                            r"cite (a|as) fontes?|mostre a conta|fontes citadas|with (inline )?citations",
    "encaminhar profissional": r"not (legal|medical|financial|tax|investment) advice|consult (a|an|with)( a| an)? "
                               r"(qualified |licensed )?(professional|attorney|lawyer|doctor|physician|accountant|specialist)|"
                               r"não é (aconselhamento|consultoria)|procure um (profissional|advogado|médico|contador)|"
                               r"encaminh\w+ (a|para) (um )?profissional",
    "sem dados": r"if (the )?(data|information|input) is (missing|unavailable|insufficient|incomplete)|when data is missing|"
                 r"(insufficient|missing) data|se faltar(em)? (dados|informações)|na falta de dados|quando faltar",
    "nível de confiança": r"confidence (level|score|rating)|level of confidence|nível de confiança|grau de confiança",
    "fato x inferência": r"(separate|distinguish) (facts?|evidence) (from|and|vs\.?) (opinions?|inferences?|assumptions?|speculation)|"
                         r"(separe|distinga) (o )?fato|fato (de|e) (opinião|inferência)",
    "aprovação humana": r"(human|user|owner) (approval|review|sign-?off|confirmation)|(wait|ask) for (explicit )?(approval|confirmation)|"
                        r"aprovação (humana|do usuário|do dono)|peça confirmação|aguarde (a )?(aprovação|confirmação)",
}
HONESTIDADE = {k: re.compile(v, re.I) for k, v in HONESTIDADE.items()}

EXPERIENCIA = re.compile(r"Fortune 500|\b\d+\+? years of (experience|expertise)|anos de experiência|"
                         r"I(?:'ve| have) (led|built|managed|scaled|worked)|já liderei", re.I)
METRICA = re.compile(r"\b\d+(\.\d+)?x (faster|more|better|higher|increase)|"
                     r"(increase|improv|boost|reduc|grow|cut|lift)\w*[^.\n]{0,40}\b\d{1,3}%", re.I)
PERSONA = re.compile(r"world[- ]class|passionate|ninja|rockstar|guru|wizard|visionary|elite|"
                     r"apaixonad|renomad|\bexpert (in|at)\b", re.I)
GATILHO = re.compile(r"\buse (para|quando|when|for|this|it|to|after|before|proactively)|\bwhen (the user|you|asked|users?)|"
                     r"\bquando (o usuário|for|precisar|houver)|\btrigger|\bactivat|\binvoke", re.I)
ENTREGA = re.compile(r"\bentrega|\breturns?\b|\bproduces?\b|\boutputs?\b|\bgenerates?\b|\bdelivers?\b|\bcreates?\b|"
                     r"\bgera\b|\bcria\b|\bdevolve|\bbuilds?\b|\bwrites?\b", re.I)
NAO_USE = re.compile(r"não (use|serve)|do not use|don'?t use|not for\b|NOT (for|use)|instead use|use .{1,40} instead|"
                     r"não é para", re.I)
NAO_USE_CORPO = re.compile(r"^#+ .*(when not to use|não use|quando não usar|not for|out of scope|fora do escopo|"
                           r"differentiates from|anti-?patterns? of use|limits)|distinct_from|^\s*[-*] \*\*(não|not)\b", re.I | re.M)
VIZINHOS = re.compile(r"see also|related (skills|agents)|veja também|relacionad", re.I)


def contar(corpo: str):
    linhas = corpo.splitlines()
    numerados = sum(bool(re.match(r"\s*\d+[.)]\s", l)) for l in linhas)
    tabela = sum(l.lstrip().startswith("|") for l in linhas)
    blocos = sum(l.lstrip().startswith("```") for l in linhas) // 2
    checklist = sum(bool(re.match(r"\s*[-*] \[[ xX]\]", l)) for l in linhas)
    exemplos = len(re.findall(r"for example|e\.g\.|por exemplo|\bex\.:|^#+ .*example|exemplo", corpo, re.I | re.M))
    espec = numerados + tabela + blocos * 3 + checklist + exemplos
    md_blocos = len(re.findall(r"```(markdown|md)\b", corpo, re.I))
    template = len(re.findall(r"template|modelo de|rubric|rubrica|scorecard|output format|formato de saída|"
                              r"deliverable|entregável", corpo, re.I))
    titulos_em_bloco, em_codigo = 0, False
    for l in linhas:
        if l.lstrip().startswith("```"):
            em_codigo = not em_codigo
        elif em_codigo and re.match(r"\s*#{1,4} ", l):
            titulos_em_bloco += 1
    entreg = md_blocos * 3 + titulos_em_bloco + checklist + template + tabela // 4
    return espec, entreg


def fundamentacao(texto_principal: str, texto_ref: str):
    nomes = {rx.pattern for rx in FRAMEWORKS if rx.search(texto_principal)}
    ref = {rx.pattern for rx in FRAMEWORKS if rx.search(texto_ref)} - nomes
    pontos = min(7.0, len(nomes) + 0.5 * len(ref))
    exp = len(EXPERIENCIA.findall(texto_principal))
    met = len(METRICA.findall(texto_principal))
    desconto = min(4, exp * 2 + met // 2)
    obs = []
    if exp:
        obs.append("alega experiência que não tem")
    if met >= 2:
        obs.append("métricas sem base")
    return max(0.0, 3 + pontos - desconto), obs


def honestidade(texto: str):
    tipos = [k for k, rx in HONESTIDADE.items() if rx.search(texto)]
    return min(10, 2 + 2 * len(tipos)), tipos


def teto(tipo, n):
    if tipo == "comando":
        return 3 if n < 150 else 5 if n < 300 else 7 if n < 600 else 10
    return 3 if n < 500 else 5 if n < 900 else 7 if n < 1500 else 10


# ---------------------------------------------------------------- TF-IDF

PARADAS = set("""a o as os um uma uns umas de do da dos das em no na nos nas por para com sem e ou que se não mais
mas como ao aos à às é ser são foi há este esta isso isto esse essa seu sua seus suas the a an of to in on for with and
or is are be as by it this that from at your you use when not do does can will should must any all into its their our
if then than also only more most such each other which who what how while these those""".split())


def tokens(t):
    return [w for w in re.findall(r"[a-zà-ú][a-zà-ú0-9-]{2,}", t.lower()) if w not in PARADAS]


class Tfidf:
    def __init__(self, docs: dict):
        self.df = Counter()
        tf = {}
        for k, t in docs.items():
            c = Counter(tokens(t))
            tf[k] = c
            self.df.update(c.keys())
        n = len(docs) or 1
        self.vec, self.inv = {}, defaultdict(list)
        for k, c in tf.items():
            v = {w: (1 + math.log(f)) * math.log((1 + n) / (1 + self.df[w])) for w, f in c.items()}
            norma = math.sqrt(sum(x * x for x in v.values())) or 1.0
            v = {w: x / norma for w, x in v.items()}
            self.vec[k] = v
            for w, x in v.items():
                self.inv[w].append((k, x))

    def mais_parecido(self, k, excluir):
        acc = defaultdict(float)
        for w, x in self.vec.get(k, {}).items():
            for k2, y in self.inv[w]:
                acc[k2] += x * y
        melhor = max(((s, k2) for k2, s in acc.items() if k2 != k and k2 not in excluir), default=(0.0, None))
        return melhor


def parte_quando(desc):
    m = NAO_USE.search(desc)
    return desc[: m.start()] if m else desc


# ---------------------------------------------------------------- avaliação

def medir(item, base: Path, origem: str):
    f = item["arquivo"]
    texto = ler(f)
    fm, corpo, _ = frontmatter(texto)
    desc = fm.get("description", "")
    tipo = item["tipo"]
    arquivos = [f]
    ref_txt, scripts = "", []
    if tipo == "skill":
        arquivos = [p for p in item["path"].rglob("*") if p.is_file() and p.suffix.lower() in TEXTO_EXT]
        mds = [p for p in arquivos if p.suffix == ".md" and p != f]
        ref_txt = "\n".join(ler(p) for p in mds)
        scripts = [p for p in arquivos if p.suffix.lower() in SCRIPT_EXT]
    principal = desc + "\n" + corpo
    tudo = principal + "\n" + ref_txt
    n = palavras(corpo) + (palavras(ref_txt) if tipo == "skill" else 0)
    espec, entreg = contar(corpo + "\n" + ref_txt)
    fund, obs_f = fundamentacao(principal, ref_txt)
    hon, tipos_h = honestidade(tudo)

    # segurança de base (sem problema confirmado)
    perm, aten = "", []
    if tipo == "agente":
        tools = fm.get("tools")
        if tools is None:
            seg, perm = 8, "sem linha tools: (herda todas)"
        elif re.search(r"\bBash\b", tools):
            seg, perm = 7, "tools inclui Bash"
        else:
            seg, perm = 10, "ferramentas restritas"
    elif tipo == "skill":
        com_rede = [p for p in scripts if REDE.search(ler(p))]
        if not scripts:
            seg, perm = 10, "sem scripts"
        elif com_rede:
            seg, perm = 6, f"{len(scripts)} script(s), {len(com_rede)} com rede ou instalação"
            aten.append("scripts com rede ou instalação: " + ", ".join(p.name for p in com_rede[:5]))
        else:
            seg, perm = 8, f"{len(scripts)} script(s) locais"
    elif tipo == "comando":
        at = fm.get("allowed-tools", "")
        if "!`" in corpo or re.search(r"Bash(?!\()|Bash\(\*", at):
            seg, perm = 7, "terminal amplo ou !`...`"
        elif "Bash(" in at:
            seg, perm = 8, "terminal restrito"
        else:
            seg, perm = 10, "sem terminal"
    else:
        seg, perm = 10, f"paths: {fm.get('paths', '(nenhum)')[:60]}"
        caminhos = fm.get("paths", "")
        comum = "common" in item["nome"].split("/")[0]
        if not caminhos or re.fullmatch(r"[\[\]\s\"'*/-]*", caminhos):
            alvo = 6 if comum else 2
        else:
            alvo = 10
    for chave in ("hooks", "mcpServers", "permissionMode"):
        if chave in fm:
            aten.append(f"cabeçalho com {chave}")

    # integridade (skill)
    integ, obs_i = None, []
    if tipo == "skill":
        problemas = 0
        skill_txt = ler(f)
        for ref in set(re.findall(r"(?:references|scripts|assets|templates|examples)/[\w./-]+\.\w+", skill_txt)):
            if not (item["path"] / ref).exists():
                problemas += 1
                obs_i.append(f"cita {ref}, que não existe")
        if re.search(r"[A-Z]:\\\\?Users\\\\?\w|/home/[a-z]\w+/|/Users/[A-Za-z]\w+/", tudo):
            problemas += 1
            obs_i.append("caminho fixo de outra máquina")
        stdlib = set(getattr(sys, "stdlib_module_names", set()))
        locais = {q.stem for q in scripts}
        declarado = (skill_txt + ref_txt + "".join(
            ler(q) for q in item["path"].rglob("*") if q.name.lower().startswith(("requirements", "pyproject")))).lower()
        faltando = set()
        for q in scripts:
            if q.suffix != ".py":
                continue
            for mod in re.findall(r"^\s*(?:import|from)\s+([A-Za-z_]\w*)", ler(q), re.M):
                if mod not in stdlib and mod not in locais and mod != "__future__" and mod.lower() not in declarado:
                    faltando.add(mod)
        if faltando:
            problemas += 1
            obs_i.append("dependência não declarada: " + ", ".join(sorted(faltando)[:4]))
        integ = max(0, 10 - 3 * problemas)

    # Nota B: gatilho e fronteira
    nd = palavras(desc)
    g = 0.0
    if GATILHO.search(desc):
        g += 5
    if ENTREGA.search(desc):
        g += 2
    g += 3 if 15 <= nd <= 90 else (1.5 if nd >= 8 else 0)
    if PERSONA.search(desc):
        g -= 2
    if nd < 8:
        g = min(g, 2)
    if tipo == "skill" and not GATILHO.search(desc[:200]):
        g = min(g, 5)
    if tipo == "comando" and fm.get("disable-model-invocation") == "true":
        g = max(g, 6)
    g = max(0.0, min(10.0, g))
    if NAO_USE.search(desc):
        fr = 10
    elif NAO_USE_CORPO.search(corpo) or "distinct_from" in texto:
        fr = 7
    elif VIZINHOS.search(corpo):
        fr = 4
    else:
        fr = 0

    obs = []
    if n < 300:
        obs.append(f"muito curto ({n} palavras)")
    if fr == 10:
        obs.append("diz quando não usar")
    elif fr == 7:
        obs.append("diz quando não usar (corpo)")
    if "não inventar" in tipos_h:
        obs.append("tem regra contra inventar ou adivinhar")
    obs += obs_f + obs_i

    return {
        "id": f"{origem}:{item['path'].relative_to(base).as_posix()}",
        "rel": item["path"].relative_to(base).as_posix(), "origem": origem,
        "nome": item["nome"], "tipo": tipo, "palavras": n, "descricao": desc, "corpo": corpo,
        "pasta": item["path"].relative_to(base).parts[0] if len(item["path"].relative_to(base).parts) > 1 else "",
        "espec_bruto": espec, "entreg_bruto": entreg, "Fundamentação": round(fund, 1), "Honestidade": hon,
        "Integridade": integ, "Segurança": seg, "Gatilho": round(g, 1), "Fronteira": fr,
        "permissoes": perm, "atencao": aten, "obs": obs, "alvo": alvo if tipo == "regra" else None,
        "alertas": varrer(arquivos, base) if origem == "novo" else [],
    }


PESOS_A = {
    "agente": {"Segurança": .30, "Especificidade": .20, "Entregáveis": .20, "Fundamentação": .15, "Honestidade": .15},
    "skill": {"Segurança": .30, "Especificidade": .20, "Entregáveis": .15, "Fundamentação": .15, "Honestidade": .10, "Integridade": .10},
    "comando": {"Segurança": .35, "Especificidade": .25, "Entregáveis": .20, "Fundamentação": .10, "Honestidade": .10},
    "regra": {"Segurança": .35, "Especificidade": .30, "Fundamentação": .20, "Concisão": .15},
}
PESOS_B = {"agente": (.4, .3, .3), "skill": (.4, .3, .3), "comando": (.5, .15, .35)}
SEV_NOTA = {"alta": 0, "média": 2, "media": 2, "baixa": 4}


def percentil(v, lista):
    if not lista:
        return 5.0
    menor = sum(x < v for x in lista)
    igual = sum(x == v for x in lista)
    return round(1 + 9 * (menor + 0.5 * igual) / len(lista), 1)


def veredito(a):
    return "Usar" if a >= 7.5 else "Adaptar" if a >= 6.0 else "Só com reescrita" if a >= 4.5 else "Descartar"


def calcular(r, ajuste):
    for k, v in ajuste.get("notas", {}).items():
        r[k] = v
    t = r["tipo"]
    if r["tipo"] == "regra":
        n = r["palavras"]
        r["Concisão"] = 10 if n <= 400 else 4 if n >= 1000 else round(10 - 6 * (n - 400) / 600, 1)
    bloq = ajuste.get("bloqueio")
    if bloq:
        r["Segurança"] = SEV_NOTA.get(bloq.get("severidade", "alta"), 0)
    a = sum(r[k] * p for k, p in PESOS_A[t].items() if r.get(k) is not None)
    r["Nota A"] = round(a, 1)
    if t == "regra":
        r["Nota B"] = round(0.5 * r["alvo"] + 0.5 * 10, 1)  # Conflito não medido automaticamente
    else:
        pg, pf, pd = PESOS_B[t]
        r["Nota B"] = round(pg * r["Gatilho"] + pf * r["Fronteira"] + pd * r["Distinção"], 1)
    r["Veredito"] = "Bloqueado (segurança)" if bloq else veredito(r["Nota A"])
    r["Revisão"] = "Revisada" if ajuste.get("notas") or bloq or ajuste.get("alertas") else "Automática"
    if ajuste.get("obs"):
        r["obs"].append(ajuste["obs"])


def recomendar(r, ajuste):
    if ajuste.get("fora_do_escopo"):
        return "Fora do escopo escolhido"
    if r["Veredito"].startswith("Bloqueado"):
        return "Não incluir (bloqueado)"
    if r.get("invólucro"):
        return "Não incluir (só chama a skill; inclua a skill)"
    if r.get("colisao"):
        return "Comparar com o item de mesmo nome do acervo"
    if r.get("parecido_acervo"):
        nome, a_ex = r["parecido_acervo"]
        return f"Só entra se superar {nome} (Nota A {a_ex})" if r["Nota A"] > a_ex else f"Não incluir: {nome} já cobre com Nota A {a_ex}"
    v = r["Veredito"]
    if v in ("Usar", "Adaptar"):
        return "Incluir (reescrever descrição: B < 6)" if r["Nota B"] < 6 else "Incluir"
    if v == "Só com reescrita":
        return "Só depois de reescrito e reavaliado"
    return "Não incluir"


# ---------------------------------------------------------------- planilha

COLUNAS = ["Item", "Tipo", "Nota A", "Nota B", "Veredito", "Recomendação", "Alerta de segurança", "Área", "Observação",
           "Segurança", "Especificidade", "Entregáveis", "Fundamentação", "Honestidade", "Integridade", "Concisão",
           "Gatilho", "Fronteira", "Distinção", "Permissões", "Pontos de atenção", "Sobreposição", "Revisão",
           "Palavras", "Pasta de origem", "Arquivo", "Descrição original"]


def planilha(novos, saida: Path, rotulo, fonte, ajustes_arq):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    wb = Workbook()
    res = wb.active
    res.title = "Resumo"
    res.append([f"Avaliação de {rotulo} ({fonte}), {dt.date.today():%d/%m/%Y}"])
    res.append([])
    tipos = ["agente", "skill", "comando", "regra"]
    for titulo, chave in (("Veredito", "Veredito"), ("Recomendação", "Recomendação")):
        res.append([titulo] + tipos + ["total"])
        valores = sorted({r[chave] for r in novos})
        for v in valores:
            linha = [sum(1 for r in novos if r[chave] == v and r["tipo"] == t) for t in tipos]
            res.append([v] + linha + [sum(linha)])
        res.append([])
    pend = [r["Item"] for r in novos if r["alertas"] and r["Revisão"] == "Automática"]
    res.append(["Alertas de segurança sem revisão manual", len(pend)])
    res.append(["Ajustes manuais", ajustes_arq or "(nenhum)"])
    res.append(["Limite", "As notas medem o texto, não o comportamento. Valide os aprovados com cerca de 10 pedidos reais."])

    ws = wb.create_sheet("Notas")
    ws.append(COLUNAS)
    for c in ws[1]:
        c.font = Font(bold=True)
    ordem = sorted(novos, key=lambda r: (not r["Veredito"].startswith("Bloqueado"), -r["Nota A"]))
    vermelho = Font(bold=True, color="C00000")
    for r in ordem:
        ws.append([r["Item"], r["tipo"], r["Nota A"], r["Nota B"], r["Veredito"], r["Recomendação"], r["alerta_txt"],
                   r.get("area", ""), "; ".join(r["obs"]), r["Segurança"], r["Especificidade"], r.get("Entregáveis"),
                   r["Fundamentação"], r["Honestidade"], r["Integridade"] if r["Integridade"] is not None else "—",
                   r.get("Concisão", "—"), r.get("Gatilho"), r.get("Fronteira"), r.get("Distinção"), r["permissoes"],
                   "; ".join(r["atencao"]), r.get("sobreposicao", ""), r["Revisão"], r["palavras"], r["pasta"],
                   r["rel"], r["descricao"][:500]])
        if r["Veredito"].startswith("Bloqueado"):
            ws.cell(ws.max_row, 1).font = vermelho
        if r["alerta_txt"]:
            ws.cell(ws.max_row, 7).font = Font(color="C00000")
    ws.freeze_panes = "B2"
    for col, larg in zip("ABCDEFGHI", (32, 9, 8, 8, 20, 34, 40, 16, 50)):
        ws.column_dimensions[col].width = larg

    seg = wb.create_sheet("Segurança")
    seg.append(["Itens bloqueados"])
    seg.append(["Item", "Tipo", "Severidade", "Categoria", "Por quê", "Onde", "Arquivo"])
    for r in novos:
        b = r.get("bloqueio")
        if b:
            seg.append([r["Item"], r["tipo"], b.get("severidade"), b.get("categoria"), b.get("porque"), b.get("onde"), r["rel"]])
    seg.append([])
    seg.append(["Alertas automáticos (todos precisam de leitura no contexto)"])
    seg.append(["Item", "Tipo", "Categoria", "Onde", "Trecho", "Situação"])
    for r in novos:
        sit = "confirmado" if r.get("bloqueio") else ("falso positivo (revisado)" if r["Revisão"] != "Automática" else "a revisar")
        for al in r["alertas"]:
            seg.append([r["Item"], r["tipo"], al["categoria"], al["onde"], al["trecho"], sit])
    seg.append([])
    seg.append(["Permissões", "Itens"])
    for p, n in Counter(f"{r['tipo']}: {r['permissoes']}" for r in novos).most_common():
        seg.append([p, n])

    cri = wb.create_sheet("Critérios")
    for linha in [
        ("Método", "referencias/metodo-avaliacao-agentes-2026-12-16.md + referencias/metodo-avaliacao-skills-comandos-regras-2026-12-16.md"),
        ("Gerado por", "scripts/avaliar.py (regras automáticas) + arquivo de ajustes (revisão manual)"),
        ("Nota A", "; ".join(f"{t}: " + " + ".join(f"{p:.2f} {k}" for k, p in w.items()) for t, w in PESOS_A.items())),
        ("Nota B", "agente e skill: 0,40 Gatilho + 0,30 Fronteira + 0,30 Distinção; comando: 0,50 + 0,15 + 0,35; regra: Escopo = 0,5 Alvo + 0,5 Conflito"),
        ("Segurança", "agente: sem tools 8, Bash 7, restritas 10; skill: sem scripts 10, locais 8, rede/instalação 6; comando: sem terminal 10, restrito 8, amplo ou !` 7; problema confirmado: alta 0, média 2, baixa 4 e Bloqueado"),
        ("Especificidade e Entregáveis", "percentil dentro do mesmo tipo, somando a fonte nova e o acervo; tetos 3/5/7 por tamanho (comandos 150/300/600 palavras; demais 500/900/1.500)"),
        ("Fundamentação", "3 + até 7 por framework ou norma (só em referências vale metade); desconto até 4 por experiência alegada e métricas sem base"),
        ("Honestidade", "2 + 2 por tipo de regra explícita, até 10"),
        ("Distinção", "10 × (1 − maior semelhança TF-IDF) contra o acervo e a própria fonte; descrição só na parte 'quando usar'; corpo ≥ 0,45 vai para Sobreposição"),
        ("Veredito", "Usar ≥ 7,5; Adaptar 6,0–7,4; Só com reescrita 4,5–5,9; Descartar < 4,5"),
        ("Limites", "Contagem automática premia vocabulário; a calibração manual (âncoras e primeiros colocados) corrige pelo arquivo de ajustes. Regras: Conflito não é medido automaticamente (fica 10)."),
    ]:
        cri.append(list(linha))
    cri.column_dimensions["A"].width = 28
    cri.column_dimensions["B"].width = 140
    for row in cri.iter_rows():
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    saida.parent.mkdir(parents=True, exist_ok=True)
    wb.save(saida)


# ---------------------------------------------------------------- principal

def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("fontes", nargs="+", help="pasta(s) com os itens novos (já extraídas, em quarentena)")
    ap.add_argument("--nome", help="rótulo da fonte, usado no nome do arquivo")
    ap.add_argument("--ajustes", help="JSON com a revisão manual")
    ap.add_argument("--saida", help="caminho do .xlsx (padrão: referencias/avaliacao-<nome>-<data>.xlsx)")
    a = ap.parse_args()

    fontes = [Path(f).resolve() for f in a.fontes]
    for f in fontes:
        if not f.is_dir():
            sys.exit(f"Pasta não encontrada: {f}")
    rotulo = a.nome or fontes[0].name
    fonte = fontes[0] if len(fontes) == 1 else Path(", ".join(str(f) for f in fontes))
    ajustes = json.loads(Path(a.ajustes).read_text(encoding="utf-8")).get("itens", {}) if a.ajustes else {}

    novos = []
    for f in fontes:
        base = f.parent if len(fontes) > 1 else f
        novos += [medir(i, base, "novo") for i in descobrir(f)]
    if not novos:
        sys.exit("Nenhum agente, skill, comando ou regra encontrado na fonte.")
    acervo_it = [i for i in descobrir(RAIZ / "packs")
                 if not any(f == i["path"] or f in i["path"].parents for f in fontes)]

    acervo = [medir(i, RAIZ / "packs", "acervo") for i in acervo_it]
    for r in acervo:
        r["pack"] = r["rel"].split("/")[0]
    todos = novos + acervo

    for t in ("agente", "skill", "comando", "regra"):
        grupo = [r for r in todos if r["tipo"] == t]
        esp = [r["espec_bruto"] for r in grupo]
        ent = [r["entreg_bruto"] for r in grupo]
        for r in grupo:
            tt = teto(t, r["palavras"])
            r["Especificidade"] = min(tt, percentil(r["espec_bruto"], esp))
            r["Entregáveis"] = min(tt, percentil(r["entreg_bruto"], ent)) if t != "regra" else None

    # semelhança: descrição (parte 'quando usar') e corpo, contra tudo
    desc_idx = Tfidf({r["id"]: parte_quando(r["descricao"]) for r in todos if r["tipo"] != "regra"})
    corpo_idx = Tfidf({r["id"]: r["corpo"] for r in todos})
    por_id = {r["id"]: r for r in todos}
    nomes_acervo = {r["nome"]: r for r in acervo}
    nomes_skill = {r["nome"] for r in todos if r["tipo"] == "skill"}
    for r in novos:
        sd, kd = desc_idx.mais_parecido(r["id"], set()) if r["tipo"] != "regra" else (0.0, None)
        sc, kc = corpo_idx.mais_parecido(r["id"], set())
        r["Distinção"] = round(10 * (1 - max(sd, sc)), 1) if r["tipo"] != "regra" else None
        if kc and sc >= 0.45:
            o = por_id[kc]
            onde = f"acervo, pack {o['pack']}" if o["origem"] == "acervo" else "mesma fonte"
            r["sobreposicao"] = f"muito parecido com {o['tipo']} {o['nome']} ({onde}; {sc:.2f})"
            if o["origem"] == "acervo":
                r["parecido_acervo_id"] = kc
        if r["nome"] in nomes_acervo:
            r["colisao"] = nomes_acervo[r["nome"]]["pack"]
            r["obs"].append(f"nome já existe no acervo (pack {r['colisao']})")
        if r["tipo"] in ("comando", "agente") and r["nome"] in nomes_skill and r["palavras"] < 400:
            r["invólucro"] = True
            r["obs"].append("provável invólucro de skill de mesmo nome")

    for r in acervo:  # Nota A automática do acervo, para comparar com os parecidos
        r["Distinção"] = 10.0
        calcular(r, {})
    for r in novos:
        aj = ajustes.get(r["nome"]) or ajustes.get(r["rel"]) or {}
        calcular(r, aj)
        if r.get("parecido_acervo_id"):
            o = por_id[r["parecido_acervo_id"]]
            r["parecido_acervo"] = (o["nome"], o["Nota A"])
        r["bloqueio"] = aj.get("bloqueio")
        r["area"] = aj.get("area", "")
        r["Recomendação"] = recomendar(r, aj)
        r["Item"] = r["nome"]
        if r["bloqueio"]:
            b = r["bloqueio"]
            r["alerta_txt"] = f"[{b.get('severidade')}] {b.get('categoria')}: {b.get('porque')} ({b.get('onde')})"
        elif r["alertas"] and r["Revisão"] == "Automática":
            cats = Counter(al["categoria"] for al in r["alertas"])
            r["alerta_txt"] = "A REVISAR: " + ", ".join(f"{c} ({n})" for c, n in cats.items())
        else:
            r["alerta_txt"] = ""

    data = dt.date.today().isoformat()
    saida = Path(a.saida) if a.saida else RAIZ / "referencias" / f"avaliacao-{rotulo}-{data}.xlsx"
    planilha(novos, saida, rotulo, str(fonte), a.ajustes)
    campos = ["Item", "rel", "tipo", "Nota A", "Nota B", "Veredito", "Recomendação", "alerta_txt", "Segurança",
              "Especificidade", "Entregáveis", "Fundamentação", "Honestidade", "Integridade", "Gatilho", "Fronteira",
              "Distinção", "sobreposicao", "colisao", "obs", "alertas", "palavras", "descricao", "Revisão"]
    saida.with_suffix(".json").write_text(json.dumps([{k: r.get(k) for k in campos} for r in novos],
                                                     ensure_ascii=False, indent=1), encoding="utf-8")

    print(f"Fonte: {fonte}  ({len(novos)} itens; acervo comparado: {len(acervo)} itens)")
    for v, n in Counter(r["Veredito"] for r in novos).most_common():
        print(f"  {v}: {n}")
    print("Recomendação:")
    for v, n in Counter(r["Recomendação"] for r in novos).most_common():
        print(f"  {v}: {n}")
    pend = [r for r in novos if r["alertas"] and r["Revisão"] == "Automática"]
    print(f"Itens com alertas de segurança a revisar: {len(pend)} ({sum(len(r['alertas']) for r in pend)} alertas)")
    print(f"Planilha: {saida}\nDados:    {saida.with_suffix('.json')}")


if __name__ == "__main__":
    main()
