"""Gera CATALOGO.md e atualiza as contagens de packs.json a partir do conteúdo de packs/.
Também confere os nomes de funcoes.json e põe o mapa de funções no início do catálogo.

Uso (na raiz do repositório):  python scripts/gerar-catalogo.py
"""
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PACKS = RAIZ / "packs"
MAX_DESC = 220


def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="ignore")
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    lines = text[3:end].strip("\n").splitlines()
    data, key, buf = {}, None, []
    for line in lines:
        m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if m and not line.startswith(" "):
            if key:
                data[key] = " ".join(buf).strip()
            key, val = m.group(1), m.group(2).strip()
            buf = [] if val in ("|", ">", "|-", ">-", "") else [val]
        elif key:
            buf.append(line.strip())
    if key:
        data[key] = " ".join(buf).strip()
    return {k: v.strip().strip('"').strip("'") for k, v in data.items()}


def short(text: str) -> str:
    text = re.sub(r"\s+", " ", text or "").replace("|", "/")
    return text if len(text) <= MAX_DESC else text[: MAX_DESC - 1].rstrip() + "…"


def mapa_funcoes(nomes: set, packs: set) -> list:
    """Confere funcoes.json e devolve as linhas da seção 'Mapa de funções'."""
    arq = RAIZ / "funcoes.json"
    if not arq.exists():
        return []
    dados = json.loads(arq.read_text(encoding="utf-8"))
    erros, out = [], ["## Mapa de funções", "",
                      "Item canônico de cada função, mantido em `funcoes.json`. "
                      "Alternativas e variantes por stack: `consultar.py funcoes <termo>` (skill montar-equipe).", "",
                      "| Função | Grupo | Canônico | Situação |", "|---|---|---|---|"]
    ids = set()
    for f in dados["funcoes"]:
        if f["id"] in ids:
            erros.append(f"id repetido: {f['id']}")
        ids.add(f["id"])
        todos = list(f.get("canonico", [])) + [a["item"] for a in f.get("alternativas", [])]
        for v in f.get("variantes", {}).values():
            todos += v
        for n in todos:
            if n not in nomes and n not in packs:
                erros.append(f"{f['id']}: '{n}' não existe no repositório")
        canon = ", ".join(f"`{n}`" for n in f.get("canonico", []))
        if f.get("variantes"):
            canon = (canon + "; " if canon else "") + "por stack: " + ", ".join(f.get("variantes"))
        out.append(f"| {f['funcao']} | {f['grupo']} | {canon} | {'aprovado' if f.get('aprovado') else 'rascunho'} |")
    if erros:
        raise SystemExit("funcoes.json com erros:\n  " + "\n  ".join(erros))
    return out + [""]


def main():
    meta = json.loads((RAIZ / "packs.json").read_text(encoding="utf-8"))
    out = ["# Catálogo", "", "Gerado por `scripts/gerar-catalogo.py`. Não edite à mão.", ""]
    totais = {"agents": 0, "skills": 0, "commands": 0, "rules": 0}
    nomes = set()
    for name in sorted(p.name for p in PACKS.iterdir() if p.is_dir()):
        root = PACKS / name
        agents = sorted((root / "agents").glob("*.md")) if (root / "agents").exists() else []
        skills = sorted(d for d in (root / "skills").iterdir() if d.is_dir()) if (root / "skills").exists() else []
        cmds = sorted((root / "commands").glob("*.md")) if (root / "commands").exists() else []
        rules = sorted(d for d in (root / "rules").iterdir() if d.is_dir()) if (root / "rules").exists() else []
        m = meta.setdefault(name, {"descricao": "", "fonte": "", "grupo": ""})
        m.update(agents=len(agents), skills=len(skills), commands=len(cmds),
                 rules=sum(len(list(d.rglob("*.md"))) for d in rules))
        for k in totais:
            totais[k] += m[k]
        nomes.update(f.stem for f in agents + cmds)
        nomes.update(d.name for d in skills)
        nomes.update("rules/" + d.name for d in rules)

        out += [f"## {name}", "", f"{m['descricao']}  ", f"Fonte: {m['fonte']}", ""]
        if agents:
            out += ["### Agentes", "", "| Arquivo | Nome | Descrição |", "|---|---|---|"]
            for f in agents:
                fm = frontmatter(f)
                out.append(f"| `{f.stem}` | {fm.get('name', '')} | {short(fm.get('description', ''))} |")
            out.append("")
        if skills:
            out += ["### Skills", "", "| Skill | Descrição |", "|---|---|"]
            for d in skills:
                fm = frontmatter(d / "SKILL.md")
                out.append(f"| `{d.name}` | {short(fm.get('description', ''))} |")
            out.append("")
        if cmds:
            out += ["### Comandos (slash)", "", "| Comando | Descrição |", "|---|---|"]
            for f in cmds:
                out.append(f"| `/{f.stem}` | {short(frontmatter(f).get('description', ''))} |")
            out.append("")
        if rules:
            out += ["### Regras", "", ", ".join(f"`{d.name}`" for d in rules), ""]

    resumo = (f"**Total:** {totais['agents']} agentes, {totais['skills']} skills, "
              f"{totais['commands']} comandos e {totais['rules']} arquivos de regras em {len(meta)} packs.")
    out[4:4] = mapa_funcoes(nomes, set(meta))
    out.insert(3, resumo + "\n")
    (RAIZ / "CATALOGO.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    (RAIZ / "packs.json").write_text(json.dumps(dict(sorted(meta.items())), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(resumo)


if __name__ == "__main__":
    main()
