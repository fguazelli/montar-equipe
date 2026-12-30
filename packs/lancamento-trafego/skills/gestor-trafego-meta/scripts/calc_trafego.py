#!/usr/bin/env python3
"""Contas de tráfego pago. Valores em reais; aceita 1234.56 ou 1.234,56.

  meta      custo máximo por venda e por lead
  verba     mídia, impostos, total e verba de aprendizado
  resultado custo por resultado, CAC, ROAS, lucro e ROI
  dividir   divide a verba diária entre públicos
"""
import argparse, re, sys

def num(s):
    s = s.replace("R$", "").strip()
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"\d{1,3}(\.\d{3})+", s):
        s = s.replace(".", "")
    try:
        v = float(s)
    except ValueError:
        raise argparse.ArgumentTypeError(f"número inválido: {s}")
    if v < 0 or v != v or v == float("inf"):
        raise argparse.ArgumentTypeError("use um valor zero ou positivo")
    return v

def pct(s):
    v = num(s.replace("%", ""))
    if v > 100:
        raise argparse.ArgumentTypeError("percentual vai de 0 a 100")
    return v / 100

def brl(v):
    t = f"{abs(v):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return ("-" if v < 0 else "") + "R$ " + t

def total(midia, imp):
    if imp >= 1:
        sys.exit("imposto precisa ser menor que 100%")
    return midia / (1 - imp)

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="c", required=True)
    m = sp.add_parser("meta")
    m.add_argument("--lucro", type=num, required=True, help="lucro por venda antes do anúncio")
    m.add_argument("--parte", type=pct, default=.30, help="%% do lucro para anúncio (padrão 30)")
    m.add_argument("--fechamento", type=pct, help="%% dos leads que compram")
    v = sp.add_parser("verba")
    v.add_argument("--diaria", type=num, required=True)
    v.add_argument("--dias", type=int, required=True)
    v.add_argument("--custo", type=num, help="custo estimado por resultado")
    v.add_argument("--conjuntos", type=int, default=1)
    r = sp.add_parser("resultado")
    r.add_argument("--gasto", type=num, required=True, help="gasto do Gerenciador, sem impostos")
    r.add_argument("--resultados", type=num, required=True)
    r.add_argument("--vendas", type=num)
    r.add_argument("--receita", type=num)
    r.add_argument("--custos", type=num, help="custos totais das vendas, sem anúncio")
    for s in (m, v, r):
        s.add_argument("--imposto", type=pct, default=.1215, help="%% sobre o valor cobrado (padrão 12.15)")
    d = sp.add_parser("dividir")
    d.add_argument("--diaria", type=num, required=True)
    d.add_argument("--piso", type=num, default=10)
    d.add_argument("publicos", nargs="+", help='"Nome=tamanho"')
    a = p.parse_args()

    if a.c == "meta":
        cac = a.lucro * a.parte
        midia = cac * (1 - a.imposto)
        print(f"Custo máximo por venda, com impostos: {brl(cac)}")
        print(f"No Gerenciador (sem impostos):        {brl(midia)}")
        if a.fechamento is not None:
            print(f"Custo máximo por lead no Gerenciador: {brl(midia * a.fechamento)}")
    elif a.c == "verba":
        if a.dias < 1 or a.conjuntos < 1:
            sys.exit("dias e conjuntos precisam ser 1 ou mais")
        midia = a.diaria * a.dias; t = total(midia, a.imposto)
        print(f"Mídia:    {brl(midia)}\nImpostos: {brl(t - midia)}\nTotal:    {brl(t)}")
        if a.custo:
            nec = 50 * a.custo / 7
            por = a.diaria / a.conjuntos
            print(f"Resultados estimados no período: {midia / a.custo:.0f}")
            print(f"Para ~50 resultados/semana: {brl(nec)}/dia por conjunto; você tem {brl(por)}")
            if por < nec:
                print("Abaixo do ideal para o aprendizado: junte conjuntos ou use evento mais frequente.")
    elif a.c == "resultado":
        t = total(a.gasto, a.imposto)
        print(f"Gasto: {brl(a.gasto)} | com impostos: {brl(t)}")
        print("Custo por resultado: " + (brl(a.gasto / a.resultados) if a.resultados else "sem resultados"))
        if a.vendas is not None:
            print("Custo por venda: " + (f"{brl(a.gasto / a.vendas)} (com impostos {brl(t / a.vendas)})" if a.vendas else "sem vendas"))
            if a.resultados:
                print(f"Fechamento: {100 * a.vendas / a.resultados:.1f}%")
        if a.receita is not None:
            if a.gasto:
                print(f"ROAS: {a.receita / a.gasto:.2f}")
            if a.custos is None:
                print("Lucro: informe --custos para calcular")
            else:
                l = a.receita - a.custos - t
                print(f"Lucro após anúncio: {brl(l)}" + (f" | ROI: {100 * l / t:.0f}%" if t else ""))
    else:
        itens = []
        for x in a.publicos:
            n, sep, q = x.rpartition("=")
            if not sep or not n:
                sys.exit(f"use Nome=tamanho: {x}")
            try:
                itens.append((n, num(q)))
            except argparse.ArgumentTypeError as e:
                sys.exit(str(e))
        soma = sum(q for _, q in itens)
        if a.piso * len(itens) > a.diaria:
            sys.exit(f"{brl(a.diaria)}/dia não cobre {len(itens)} conjuntos com piso de {brl(a.piso)}. Junte públicos.")
        if not soma:
            sys.exit("informe tamanhos maiores que zero")
        livre = a.diaria - a.piso * len(itens)
        for n, q in itens:
            print(f"{n}: {brl(a.piso + livre * q / soma)}/dia")
        print("Para comparar públicos de forma justa, prefira partes iguais.")

if __name__ == "__main__":
    main()
