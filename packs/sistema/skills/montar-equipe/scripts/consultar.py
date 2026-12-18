"""Consulta o repositório de agentes e skills sem ler o CATALOGO.md inteiro.

Uso:
  python consultar.py funcoes [<termo>...]        # mapa de funções: canônico e alternativas
  python consultar.py packs                       # lista os packs com descrição e contagens
  python consultar.py itens <pack> [<pack> ...]   # itens dos packs, com descrição
  python consultar.py buscar <termo> [<termo>...] # busca em nome e descrição de todos os itens
  python consultar.py instalados <dir_projeto>    # o que já está em <dir_projeto>/.claude

O repositório é localizado pela variável AGENTES_SKILLS_REPO ou, na falta dela,
em C:\\Projetos\\agentes-e-skills.
"""
import json
import os
import re
import sys
from pathlib import Path

REPO = Path(os.environ.get("AGENTES_SKILLS_REPO", r"C:\Projetos\agentes-e-skills"))
MAX = 260
LIMITE = 30


def frontmatter(path: Path) -> dict:
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return {}
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    data, key, buf = {}, None, []
    for line in text[3:end].strip("\n").splitlines():
        m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if m and not line.startswith(" "):
            if key:
                data[key] = " ".join(buf)
            key, val = m.group(1), m.group(2).strip()
            buf = [] if val in ("|", ">", "|-", ">-", "") else [val]
        elif key:
            buf.append(line.strip())
    if key:
        data[key] = " ".join(buf)
    return {k: re.sub(r"\s+", " ", v).strip().strip('"').strip("'") for k, v in data.items()}


def short(t):
    return t if len(t) <= MAX else t[: MAX - 1] + "…"


def itens(pack: str):
    root = REPO / "packs" / pack
    out = []
    for f in sorted((root / "agents").glob("*.md")) if (root / "agents").exists() else []:
        out.append(("agente", f.stem, frontmatter(f).get("description", "")))
    for d in sorted((root / "skills").iterdir()) if (root / "skills").exists() else []:
        out.append(("skill", d.name, frontmatter(d / "SKILL.md").get("description", "")))
    for f in sorted((root / "commands").glob("*.md")) if (root / "commands").exists() else []:
        out.append(("comando", f.stem, frontmatter(f).get("description", "")))
    for d in sorted((root / "rules").iterdir()) if (root / "rules").exists() else []:
        out.append(("regras", d.name, "regras de código para " + d.name))
    return out


def indice(meta):
    """nome -> (tipo, pack, descrição) de todos os itens; regras como rules/<tema>."""
    idx = {}
    for p in meta:
        for tipo, nome, desc in itens(p):
            idx[("rules/" + nome) if tipo == "regras" else nome] = (tipo, p, desc)
    return idx


def rotulo(nome, idx, meta):
    if nome in idx:
        tipo, pack, _ = idx[nome]
        return f"{nome} [{tipo}, {pack}]"
    if nome in meta:
        return f"{nome} [pack inteiro]"
    return f"{nome} [NÃO ENCONTRADO]"


def funcoes(meta, termos):
    arq = REPO / "funcoes.json"
    if not arq.exists():
        print("(funcoes.json não existe; use buscar)")
        return
    idx = indice(meta)
    for f in json.loads(arq.read_text(encoding="utf-8"))["funcoes"]:
        alvo = json.dumps(f, ensure_ascii=False).lower()
        if termos and not all(t in alvo for t in termos):
            continue
        status = "" if f.get("aprovado") else " (rascunho)"
        print(f"## {f['id']} [{f['grupo']}]{status}: {f['funcao']}")
        if f.get("canonico"):
            print("  canônico: " + "; ".join(rotulo(n, idx, meta) for n in f["canonico"]))
        for k, nomes in f.get("variantes", {}).items():
            print(f"  variante {k}: " + "; ".join(rotulo(n, idx, meta) for n in nomes))
        for a in f.get("alternativas", []):
            print(f"  alternativa: {rotulo(a['item'], idx, meta)} -> {a['quando']}")


def main():
    if not (REPO / "packs.json").exists():
        sys.exit(f"Repositório não encontrado em {REPO}. Defina AGENTES_SKILLS_REPO.")
    meta = json.loads((REPO / "packs.json").read_text(encoding="utf-8"))
    cmd, args = (sys.argv[1] if len(sys.argv) > 1 else "packs"), sys.argv[2:]

    if cmd == "funcoes":
        funcoes(meta, [a.lower() for a in args])
    elif cmd == "packs":
        for p, m in meta.items():
            print(f"{p} [ag={m['agents']} sk={m['skills']} cmd={m['commands']} rules={m['rules']}] {m['descricao']}")
    elif cmd == "itens":
        for p in args:
            if p not in meta:
                print(f"## {p}: pack inexistente")
                continue
            print(f"## {p}")
            for tipo, nome, desc in itens(p):
                print(f"- [{tipo}] {nome}: {short(desc)}")
    elif cmd == "buscar":
        termos = [a.lower() for a in args]
        achados = []
        for p in meta:
            for tipo, nome, desc in itens(p):
                alvo = f"{nome} {desc}".lower()
                if all(t in alvo for t in termos):
                    # termo no nome vale mais; descrição revisada (Use para) vem antes
                    peso = sum(t in nome.lower() for t in termos) * 2 + ("use para" in desc.lower())
                    achados.append((-peso, p, nome, tipo, desc))
        achados.sort()
        for _, p, nome, tipo, desc in achados[:LIMITE]:
            print(f"- [{tipo}] {nome} ({p}): {short(desc)}")
        if len(achados) > LIMITE:
            print(f"... mais {len(achados) - LIMITE} resultados; refine com mais termos.")
    elif cmd == "instalados":
        base = Path(args[0] if args else ".") / ".claude"
        man = base / ".agentes-e-skills.json"
        print("manifesto:", man.read_text(encoding="utf-8-sig") if man.exists() else "(nenhum)")
        for sub in ("agents", "skills", "commands", "rules"):
            d = base / sub
            nomes = sorted(x.stem if x.is_file() else x.name for x in d.iterdir()) if d.exists() else []
            print(f"{sub}: {', '.join(nomes) or '-'}")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
