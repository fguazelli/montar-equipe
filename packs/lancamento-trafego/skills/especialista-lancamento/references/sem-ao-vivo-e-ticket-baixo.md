# Lançamento sem ao vivo, produto barato e público pequeno

**Complemento:** o método original prevê evento ao vivo e não trata destes casos. Tudo neste arquivo é adaptação.

## Quando trocar o evento ao vivo por um desafio

Quando o especialista não quer ou não pode aparecer, quando o produto é barato ou quando já existe material que o público pode usar sozinho. Se a pessoa não sabe o que ensinar ao vivo, ofereça esta saída antes de inventar um tema.

## Desafio assíncrono

Um resultado pequeno por dia, em 5 a 10 dias, com material pronto (PDF, áudio ou vídeo curto) que a pessoa faz na própria hora.

| Momento | O que acontece |
|---|---|
| Véspera | Entrega do material por e-mail **e** no grupo |
| Cada dia | Um lembrete com a tarefa do dia; uma pergunta para colher respostas |
| Penúltimo dia | Aviso de que amanhã haverá uma continuação |
| Último dia | Última tarefa e abertura da oferta |
| Carrinho (4 a 5 dias) | O que vem na oferta, dúvida mais comum, fala real de participante com autorização, prazo |
| Depois | Encerramento, agradecimento, depoimentos e debriefing |

A oferta continua o que a pessoa acabou de experimentar. Prazo e bônus precisam ser reais; se o produto continua à venda depois, diga isso.

```bash
# caminho relativo à pasta da skill; use python3 se não houver python
python scripts/cronograma.py --evento 2027-03-08 --sem-ao-vivo --dias 7
```

## A conta do produto barato

Faça antes de planejar anúncios.

```
líquido por venda   = (preço - taxa - impostos) x (1 - taxa de reembolso)
CPL de empate       = conversão de inscrito em venda x líquido por venda
CPL alvo            = conversão x (líquido por venda - lucro desejado por venda)
```

**Com verba fixa:** vendas necessárias = (lucro desejado + verba total) / líquido por venda; CPL máximo = verba de captação / (vendas necessárias / conversão).

**Partindo de um CPL estimado:** margem por venda = líquido por venda - (CPL / conversão); vendas necessárias = lucro desejado / margem por venda. Se a margem for zero ou negativa, o anúncio pago não fecha a conta.

Confirme a taxa no painel da plataforma. Sem histórico, use três cenários e chame-os de hipótese. Se o custo real por inscrito ficar acima do CPL de empate, o anúncio dá prejuízo (no empate o lucro é zero, e sobra nada para ferramentas e remarketing): diga isso com o número. Saídas: captação orgânica, pacote de produtos para subir o preço, order bump, ou tratar o anúncio como compra de lista com teto definido pela pessoa.

**Regra de pausa.** Escreva no plano o valor em reais, calculado com a conversão do cenário **provável**: se o custo por inscrito passar do CPL de empate desse cenário depois de 3 dias, pause e troque criativo ou página. Nunca use o empate do cenário otimista como limite, porque ele deixa o prejuízo correr. Só mantenha acima do empate se a pessoa decidiu comprar lista, com teto total em reais.

## Público pequeno

- Comece pelas pessoas que já conhecem o projeto: mensagem pessoal, grupos em que ela participa com permissão, parceiros da mesma área.
- Defina um mínimo de inscritos e uma data para conferir. Abaixo dele, mantenha o desafio, trate como teste e use as respostas na próxima vez.
- Corte o que exige equipe: URA, SMS, blog de aquecimento, várias remessas de criativos.

## O que não sai do plano

Ver "Itens obrigatórios" no [SKILL.md](../SKILL.md). Para pesquisa com pouco tempo: leia comentários de 3 concorrentes e de produtos parecidos, converse com 5 pessoas do público ou faça uma sequência de stories, e anote as frases literais.
