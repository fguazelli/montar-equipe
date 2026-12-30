#!/usr/bin/env python3
"""Gera o cronograma datado de um lançamento de 30 dias.

O calendário original tem 22 dias de preparação, 4 de evento e 4 de vendas.
Nos formatos de 1 e 14 dias só muda a duração do evento.

Uso:
    python cronograma.py --evento 2027-03-08 [--formato 1|4|14] [--carrinho 4] [--saida md|csv]
    python cronograma.py --inicio 2027-02-14
    python cronograma.py --evento 2027-03-08 --sem-ao-vivo [--dias 7]   # desafio assíncrono
"""
import argparse
import csv
import sys
from datetime import date, timedelta

PREPARO = 22
SEMANA = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]


def data(texto):
    try:
        return date.fromisoformat(texto)
    except ValueError:
        raise argparse.ArgumentTypeError(f"data inválida: {texto} (use AAAA-MM-DD)")


def positivo(texto):
    n = int(texto)
    if n < 1:
        raise argparse.ArgumentTypeError("use 1 ou mais")
    return n


def feriados(ano):
    """Feriados nacionais, mais Carnaval e Corpus Christi."""
    a, b, c = ano % 19, ano // 100, ano % 100
    h = (19 * a + b - b // 4 - (b - (b + 8) // 25 + 1) // 3 + 15) % 30
    l = (32 + 2 * (b % 4) + 2 * (c // 4) - h - c % 4) % 7
    m = (a + 11 * h + 22 * l) // 451
    mes, dia = divmod(h + l - 7 * m + 114, 31)
    pascoa = date(ano, mes, dia + 1)
    f = {
        date(ano, 1, 1): "Ano Novo",
        date(ano, 4, 21): "Tiradentes",
        date(ano, 5, 1): "Dia do Trabalho",
        date(ano, 9, 7): "Independência",
        date(ano, 10, 12): "N. Sra. Aparecida",
        date(ano, 11, 2): "Finados",
        date(ano, 11, 15): "Proclamação da República",
        date(ano, 11, 20): "Consciência Negra",
        date(ano, 12, 25): "Natal",
    }
    for delta, nome in [(-48, "Carnaval"), (-47, "Carnaval"), (-2, "Sexta-feira Santa"),
                        (0, "Páscoa"), (60, "Corpus Christi")]:
        f[pascoa + timedelta(delta)] = nome
    return f


def montar(evento, formato, carrinho, sem_ao_vivo=False):
    """Devolve [(dia, data, fase, [(área, tarefa)])]. Dia 1 = início do projeto."""
    primeiro, pitch = PREPARO + 1, PREPARO + formato
    fecha = pitch + carrinho
    marcos = {}

    def m(dia, area, texto):
        marcos.setdefault(dia, []).append((area, texto))

    m(1, "copy", "Pesquisa de público e de 3 concorrentes")
    m(1, "infra", "Domínio, e-mail profissional e ferramenta de e-mail/CRM")
    m(1, "tráfego", "Acessos às contas de anúncio e validação do domínio")
    m(2, "copy", "Persona, promessa e nome do evento")
    m(2, "copy", "Textos das páginas de captura e obrigado, e-mail de confirmação e boas-vindas")
    m(2, "tráfego", "Públicos e verba; conta do custo máximo por inscrito")
    m(2, "copy", "Política de privacidade, com link nas páginas")
    m(3, "conteúdo", "Linha editorial e calendário T.A.C.O.")
    m(3, "design/web", "Brandbook; páginas montadas; criativos da remessa 01; capa do grupo")
    m(2, "infra", "Autenticação do domínio de e-mail (SPF, DKIM, DMARC)")
    m(3, "infra", "Pixels e automação de boas-vindas; inscrição de teste no celular, do formulário ao grupo")
    m(4, "tráfego", "Captação no ar")
    m(4, "copy", "Pesquisa de leads no ar, enviada nas boas-vindas")
    for n, dia in enumerate((4, 7, 10, 13, 16), 1):
        m(dia, "tráfego", f"Remessa {n:02d} de criativos de captação (dia sugerido)")
    m(9, "tráfego", "Revisão de métricas")
    m(9, "conteúdo", "Conteúdos e parcerias de divulgação" if sem_ao_vivo else "Início das lives e collabs")
    m(primeiro - 8, "copy", "Contagem regressiva pronta em todos os canais")
    for falta in range(7, 1, -1):
        m(primeiro - falta, "conteúdo", f"Faltam {falta} dias")
    if sem_ao_vivo:
        m(primeiro - 8, "conteúdo", "Material do desafio pronto e revisado")
        m(primeiro - 1, "conteúdo", "É amanhã: enviar o material por e-mail e no grupo")
        m(primeiro - 1, "infra", "Teste de entrega do material")
    else:
        m(primeiro - 1, "conteúdo", "É amanhã")
        m(primeiro - 1, "infra", "Teste da transmissão")
        m(18, "conteúdo", "Desafio de micro resultado; live com case de sucesso")
    m(min(pitch - 7, primeiro - 3), "infra", "Prazo: produto cadastrado na plataforma, com pixel no checkout")
    m(primeiro - 1, "infra", "Compra de teste; recuperação ativa")
    m(primeiro - 1, "design/web", "Página de vendas pronta e oculta")
    m(primeiro - 5, "copy", "Tabular a pesquisa de leads e ajustar roteiro, página de vendas e objeções")
    m(primeiro - 2, "infra", "Order bump, upsell e recuperação montados")
    for n in range(1, formato + 1):
        if sem_ao_vivo:
            m(PREPARO + n, "conteúdo", f"Desafio, dia {n}: lembrete da tarefa no grupo e por e-mail")
            if n == formato - 1:
                m(PREPARO + n, "copy", "Avisar que amanhã há uma continuação")
        else:
            m(PREPARO + n, "conteúdo", ("É hoje / ao vivo: " if n == 1 else "Ao vivo: ") + f"dia {n} do evento")
    m(pitch, "copy", "Abertura da oferta" if sem_ao_vivo else "PITCH: inscrições abertas")
    if carrinho > 2:
        m(pitch + 2, "conteúdo", "Extra: experiência do produto aberta ao público (aula ou amostra)")
    m(fecha, "conteúdo", "Live de encerramento" if not sem_ao_vivo else "Mensagem de encerramento no grupo")
    if carrinho > 1:
        m(pitch + 1, "copy", "4 motivos (bônus)")
    if carrinho > 3:
        m(fecha - 3, "copy", "3 dias para encerrar")
    if carrinho > 2:
        m(fecha - 2, "copy", "Faltam 48 horas")
    if carrinho > 1:
        m(fecha - 1, "copy", "Encerra amanhã: objeções e FAQ")
    m(fecha, "copy", "ENCERRA HOJE: últimas horas; carrinho fecha")
    m(fecha + 1, "design/web", "Página de espera no ar")
    m(fecha + 1, "conteúdo", "Pesquisas e coleta de depoimentos")
    m(fecha + 7, "gestão", "Debriefing concluído (prazo sugerido)")

    # dias sem marco recebem a rotina da fase, para o calendário não ter buracos
    for dia in range(1, fecha + 1):
        areas = {area for area, _ in marcos.get(dia, [])}
        if areas and dia < 4:
            continue
        if 8 < dia <= PREPARO and "conteúdo" not in areas:
            m(dia, "conteúdo", "Publicar conteúdo T.A.C.O.")
        if "tráfego" in areas:
            continue
        if dia <= 8:
            m(dia, "tráfego", "Rotina: otimizar a captação, planilhar leads e revisar CPL")
        elif dia <= PREPARO:
            m(dia, "tráfego", "Rotina: otimizar e planilhar")
        else:
            m(dia, "tráfego", "Rotina: remarketing e relatório diário")
            m(dia, "suporte", "Responder dúvidas")

    def fase(dia):
        limites = [(3, "1. Gênesis"), (8, "2. Convite"), (17, "3a. Convite+"), (PREPARO, "3b. Aquecimento"),
                   (pitch, "4. Desafio" if sem_ao_vivo else "4. Evento"), (fecha, "5. Amplificação")]
        return next((nome for fim, nome in limites if dia <= fim), "6. Pós")

    inicio = evento - timedelta(PREPARO)
    dias = sorted(set(range(1, fecha + 1)) | set(marcos))
    return [(d, inicio + timedelta(d - 1), fase(d), marcos.get(d, [])) for d in dias]


def avisos(linhas, evento, formato, carrinho, hoje):
    saida = []
    inicio, fecha = linhas[0][1], evento + timedelta(formato - 1 + carrinho)
    if evento <= hoje:
        saida.append("A data do evento já chegou ou passou.")
    elif inicio < hoje:
        saida.append(f"Prazo curto: faltam {(evento - hoje).days} dias para o evento e o método prevê "
                     f"{PREPARO}. Adie o evento ou corte escopo.")
    for ano in range(inicio.year, fecha.year + 1):
        for d, nome in sorted(feriados(ano).items()):
            if evento - timedelta(1) <= d <= fecha:
                saida.append(f"{nome} ({d:%d/%m}) cai na véspera, no evento ou no carrinho.")
            elif inicio <= d < evento:
                saida.append(f"{nome} ({d:%d/%m}) cai na captação ou no aquecimento.")
    periodo = [inicio + timedelta(n) for n in range((fecha - inicio).days + 1)]
    if any((d.month == 11 and d.day >= 20) or (d.month == 12 and d.day >= 15) for d in periodo):
        saida.append("O período pega Black Friday ou o fim de ano: anúncios tendem a custar mais.")
    if fecha.weekday() >= 5:
        saida.append(f"O carrinho fecha num {'sábado' if fecha.weekday() == 5 else 'domingo'}: "
                     "confirme plantão de suporte.")
    return saida


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="")
    p = argparse.ArgumentParser(description="Cronograma datado do lançamento")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--evento", type=data, help="primeiro dia do evento")
    g.add_argument("--inicio", type=data, help="dia 1 do projeto")
    p.add_argument("--formato", type=int, choices=(1, 4, 14), help="duração do evento em dias")
    p.add_argument("--sem-ao-vivo", action="store_true", help="desafio assíncrono no lugar do evento ao vivo")
    p.add_argument("--dias", type=positivo, help="duração do desafio, com --sem-ao-vivo")
    p.add_argument("--carrinho", type=positivo, default=4, help="dias de vendas após o dia do pitch; o carrinho fica aberto N+1 dias")
    p.add_argument("--saida", choices=("md", "csv"), default="md")
    p.add_argument("--hoje", type=data, default=date.today(), help=argparse.SUPPRESS)
    a = p.parse_args()

    evento = a.evento or a.inicio + timedelta(PREPARO)
    if a.dias and not a.sem_ao_vivo:
        p.error("--dias só vale com --sem-ao-vivo")
    if a.formato and a.sem_ao_vivo:
        p.error("com --sem-ao-vivo use --dias, não --formato")
    duracao = (a.dias or 7) if a.sem_ao_vivo else (a.formato or 4)
    linhas = montar(evento, duracao, a.carrinho, a.sem_ao_vivo)
    alertas = avisos(linhas, evento, duracao, a.carrinho, a.hoje)

    if a.saida == "csv":
        w = csv.writer(sys.stdout)
        w.writerow(["Dia", "Data", "Semana", "Fase", "Área", "Tarefa", "Responsável", "Status"])
        for d, dt, fase, marcos in linhas:
            for area, texto in marcos:  # uma linha por tarefa, para atribuir responsável
                w.writerow([d, f"{dt:%d/%m/%Y}", SEMANA[dt.weekday()], fase, area, texto, "", ""])
        for aviso in alertas:
            print("AVISO:", aviso, file=sys.stderr)
        return

    for aviso in alertas:
        print(f"> **Aviso:** {aviso}\n")
    print("| Dia | Data | Fase | Área e tarefa |\n|---|---|---|---|")
    for d, dt, fase, marcos in linhas:
        texto = "<br>".join(f"**{area}:** {t}" for area, t in marcos)
        if dt < a.hoje:
            texto = "*(data já passou)*<br>" + texto
        print(f"| {d} | {SEMANA[dt.weekday()]} {dt:%d/%m/%Y} | {fase} | {texto} |")


if __name__ == "__main__":
    main()
