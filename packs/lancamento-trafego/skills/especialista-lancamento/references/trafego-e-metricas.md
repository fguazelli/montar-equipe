# Tráfego, metas e métricas

Sumário: [Preparação](#1-preparação-dias-1-a-3) · [Campanhas por fase](#2-campanhas-por-fase) · [Metas](#3-metas-de-trás-para-frente) · [Métricas](#4-métricas-diárias) · [Diagnóstico](#5-complemento-diagnóstico) · [O que mudou](#6-complemento-o-que-mudou-desde-o-material)

## 1. Preparação (dias 1 a 3)

1. Levante os números anteriores: investimento, leads, custo por lead e canal.
2. Garanta os acessos a Meta Ads e Google Ads e valide o domínio no gerenciador de negócios.
3. Configure contas, públicos, pixels, eventos com API de conversão e pagamento.
4. Se houver verba, rode nutrição: distribuição de conteúdo com objetivo de alcance. O botão promover é opcional. A planilha do método divide essa verba pela quantidade de vídeos e impulsiona cada um por 7 dias.
5. Divida a verba entre **distribuição, captação e remarketing**.

O método não fixa percentuais: na planilha de verba, esses três campos estão em branco para cada um preencher. Se propuser uma divisão, diga que é ponto de partida e baseie-a no histórico.

### Públicos a criar

| Origem | Públicos | Janelas (dias) |
|---|---|---|
| Instagram e Facebook | Envolvimento com cada perfil | 30, 60, 90, 180, 365 |
| Vídeos na Meta | Assistiram 25%, 50%, 75% e 95% | 30, 60, 90, 180, 365 |
| Pixel | Visita à página, início de checkout, compra, evento | 30, 60, 90, 180 |
| YouTube | Inscritos, curtidas, compartilhamentos, visita ao canal, viu vídeo, viu anúncio, playlist | 30, 60, 90, 180, 540 |
| Site, no Google | Visitantes | 30, 60, 90, 180, 540 |

Padronize os nomes como `ORIGEM - AÇÃO - JANELA` (por exemplo, `IG - ENVOLVIMENTO - 30D`), para que qualquer pessoa da equipe ache o público certo. Exclua compradores das campanhas de venda. **Complemento:** em conta pequena, comece só com envolvimento (30 e 90 dias), visitantes, leads, checkout e compradores para exclusão. Confirme as janelas máximas de cada plataforma, porque mudam.

## 2. Campanhas por fase

| Fase | Campanha | Criativos |
|---|---|---|
| Convite e Convite+ | Captação de leads | Cinco remessas (01 a 05), para renovar antes de saturar |
| Aquecimento | Antecipação para quem já se inscreveu | Lembrete genérico e "faltam X dias", um para cada dia |
| Evento | Remarketing do evento | "Hoje tem live, ative o lembrete", "ao vivo", "aula X liberada", antecipação do último dia |
| Vendas | Remarketing de vendas | Inscrições abertas, 4 motivos (bônus), 3 dias, 2 dias, encerra hoje, última chance, recuperação |
| Amplificação | Upsell ou oferta complementar | Compradores que não levaram no checkout (o order bump só existe dentro do checkout) |

Antes de subir qualquer campanha, três conferências: páginas (pixel e conversão), criativos e orçamento.

Todo dia: otimizar, planilhar, relatar e sugerir criativos novos a partir dos que performam melhor.

**Complemento: remessas.** Se não houver ritmo definido, distribua as cinco nos dias 4, 7, 10, 13 e 16. A primeira testa ângulos diferentes; as seguintes aprofundam o ângulo vencedor.

## 3. Metas de trás para frente

O método pede uma **meta de leads diária**. Para chegar nela:

```
vendas necessárias = meta de faturamento / preço médio
presentes          = vendas necessárias / conversão de presente em venda
leads necessários  = presentes / taxa de comparecimento
verba de captação  = leads necessários x CPL
meta diária        = leads necessários / dias de captação
```

A planilha do método separa **comparecimento** (quantos leads aparecem no evento) de **conversão** (quantos presentes compram) e soma uma estimativa de upsell. Monta três cenários: bom, ótimo e excelente. Separar as duas taxas mostra onde agir: comparecimento baixo é problema de aquecimento; conversão baixa é problema de oferta.

**Cuidado com os números da planilha.** Ela vem preenchida com CPL de R$ 2, comparecimento de 70% a 100%, conversão de 11%, 20% e 30% dos presentes e 10% a mais de upsell. São valores de preenchimento, muito otimistas para público frio. Não os use como meta nem como referência.

**Complemento.** As taxas e o CPL vêm do histórico da pessoa. Sem histórico, calcule três cenários (conservador, provável, otimista), chame-os de hipótese e recalcule com o CPL real após 3 dias de captação. O limite para pausar anúncio é o CPL de empate do cenário provável, nunca o do otimista. Desconte os leads orgânicos e os da base antiga. Verifique também se a conta fecha: verba total, taxas e reembolso cabem no faturamento previsto?

Exemplo ilustrativo: meta de R$ 50.000 com produto de R$ 500 pede 100 vendas; com 10% dos presentes comprando, 1.000 presentes; com 20% de comparecimento, 5.000 leads (2% dos leads compram); com CPL de R$ 4, R$ 20.000 de captação; em 14 dias de captação (use os dias reais; no cronograma padrão são 19, do dia 4 ao 22), cerca de 357 leads por dia. Se só há R$ 8.000 para captação, já separado o remarketing, o cenário comporta 2.000 leads, 40 vendas e R$ 20.000. Mostre essa diferença antes de o dinheiro ser gasto.

### Quanto pode custar um inscrito (complemento)

```
líquido por venda = (preço - taxa da plataforma - impostos) x (1 - taxa de reembolso)
conversão total   = comparecimento x conversão de presentes
CPL de empate     = conversão total x líquido por venda      (lucro zero)
CPL alvo          = conversão total x (líquido por venda - lucro desejado por venda)
```

Confirme a taxa no painel da plataforma. Reserve a verba de remarketing e de distribuição **antes** de dividir o restante pelo CPL. Confira também o caixa: o anúncio pode vencer antes do saque das vendas, e o limite do MEI e a nota fiscal precisam ser vistos com um contador.

## 4. Métricas diárias

| Métrica | Cálculo | O que revela |
|---|---|---|
| CTR | cliques / impressões | Força do criativo |
| Carregamento da página | visualizações da página / cliques no link | Página lenta ou clique acidental |
| Conversão da captura | leads / visitas à página | Página e coerência com o anúncio |
| Conversão da página de obrigado | entradas no grupo / leads | Clareza do próximo passo |
| CPL do dia | gasto do dia / leads do dia | Tendência |
| CPL total | gasto total / leads totais | Saúde da campanha |
| Meta de leads diária | realizado x previsto | Se vai dar tempo |
| Frequência (remarketing) | impressões / alcance | Saturação |
| Alcance (remarketing) | pessoas únicas | Se a base está sendo lembrada |

O controle diário do método registra, por dia: impressões, cliques no link, visualizações da página, percentual de carregamento, leads, conversão, CPL e gasto. São **quatro abas separadas**: feed quente, stories quente, feed frio e stories frio. Sem essa separação, o público quente esconde o prejuízo do frio.

**E-mail:** abertura, clique, clique por abertura, cancelamento e devolução. O relatório do método separa os envios por tipo (conteúdo, antecipação, ativação, vendas) e por temperatura (quente, morno, frio), com leads, data, hora e assunto. Destaca os três melhores assuntos de cada temperatura e usa a **média ponderada** pelo número de leads, para que um envio pequeno não distorça o resultado. Inclui também os gastos com URA, SMS e ferramenta de e-mail.

**Complemento: formato do relatório.** Três linhas bastam: o que aconteceu (número contra meta), a causa provável, a decisão de hoje. Uma tabela sem decisão não é relatório.

## 5. Complemento: diagnóstico

Siga o funil na ordem e conserte o primeiro elo quebrado. Os de baixo dependem dele.

| Sintoma | Suspeite de | Primeira ação |
|---|---|---|
| CTR baixo | Gancho fraco ou público errado | Testar 3 ganchos novos no mesmo público |
| CTR bom, captura baixa | Página diferente do anúncio, lenta ou ruim no celular | Repetir a promessa do anúncio no título; medir velocidade |
| Muitos leads na plataforma, poucos no CRM | Pixel duplicado ou formulário quebrado | Inscrição de teste de ponta a ponta |
| Captura boa, poucos no grupo | Página de obrigado confusa | Uma só ação, botão visível, reforço por e-mail |
| CPL subindo dia a dia | Criativo saturado | Antecipar a próxima remessa |
| Muitos leads, pouca gente ao vivo | Contagem fraca ou leads desqualificados | Reforçar "é hoje" e "ao vivo"; rever o ângulo do convite |
| Muita gente ao vivo, pouca venda | Oferta, preço ou objeção não tratada | Perguntar a quem não comprou; reforçar objeção e prova |
| Muitos checkouts, pouca compra | Pagamento recusado ou fricção | Ativar recuperação; oferecer Pix e outro cartão |

Com pouco volume, a variação de um dia é ruído. Espere amostra suficiente antes de cortar um criativo, salvo erro óbvio.

## 6. Complemento: o que mudou desde o material

O material é de 2021. Confirme nas plataformas antes de dar instruções de clique, porque nomes e menus mudam.

- "Discovery" no YouTube e outros formatos do Google mudaram de nome e de tipo de campanha.
- O antigo "gerenciador de negócios" (BM) passou por mudanças de nome e de menus.
- A medição ficou menos precisa com as restrições de privacidade. A API de conversão deixou de ser um extra. Compare sempre os leads da plataforma com os do CRM e confie no CRM.
- Pix passou a ser meio de pagamento central, ao lado do boleto.
- WhatsApp: disparo em massa por ferramenta não oficial arrisca o bloqueio do número. Prefira a API oficial ou grupos.

Se houver conector de anúncios disponível, busque os números direto nele em vez de pedir que a pessoa os digite.
