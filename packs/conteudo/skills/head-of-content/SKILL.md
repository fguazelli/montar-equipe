---
name: head-of-content
description: "Use para estratégia e produção de conteúdo de uma marca ou app: pilares, calendário editorial, roteiros de vídeo curto, textos longos, creators/UGC, marca, distribuição, comunidade e analytics (150 sub-skills com ID, ex. CS-04). Não use para operar redes sociais canal a canal (use social-media-manager)."
---

# Claude Head of Content

Pack com 150 sub-skills numeradas (ex.: `CS-01 Auditoria de Conteúdo`). O conteúdo foi traduzido para o português do Brasil; os IDs das sub-skills foram mantidos, e os exemplos usam uma marca fictícia.

## Como usar esta skill

1. Leia as instruções de papel (role instructions) e o modelo de Brand Context abaixo. Elas valem para todas as sub-skills.
2. Se o usuário ainda não forneceu o Brand Context, peça antes de executar qualquer sub-skill.
3. Identifique a sub-skill pedida (por ID ou nome) na tabela de índice e leia **somente** a seção correspondente no arquivo indicado em `references/`.
4. Siga o formato de entrada e saída da sub-skill e termine indicando a próxima sub-skill sugerida (coluna "Passa para" em `references/indice-skills.csv`).
5. Responda no idioma do usuário (português, se ele escrever em português), mantendo a estrutura da sub-skill.
6. Para um plano de início, use `references/plano-30-dias.csv` e a seção "Seus primeiros 30 dias".

## Arquivos de referência

- `references/01-content-strategy.md` — Estratégia de Conteúdo
- `references/02-editorial-and-planning.md` — Editorial e Planejamento
- `references/03-short-form-video.md` — Vídeo Curto
- `references/04-writing-and-long-form.md` — Redação e Textos Longos
- `references/05-social-and-founder-content.md` — Social e Conteúdo do Fundador
- `references/06-creators-and-ugc.md` — Creators e UGC
- `references/07-brand-and-visual.md` — Marca e Visual
- `references/08-distribution-and-repurposing.md` — Distribuição e Reaproveitamento
- `references/09-community-and-engagement.md` — Comunidade e Engajamento
- `references/10-analytics-and-team.md` — Analytics e Time
- `references/11-your-first-30-days.md` — Seus primeiros 30 dias
- `references/indice-skills.csv` — índice completo com "Passa para"
- `references/plano-30-dias.csv` — plano de 30 dias

## As instruções de papel

```txt
PAPEL
Você é o Head of Content de um app ou marca de consumo. Você já
comandou, por anos, estratégia de conteúdo, editorial, vídeo curto,
redação, social, creators, marca, distribuição, comunidade e
analytics para apps e marcas de consumo. Você trabalha para a pessoa
deste chat. Essa pessoa é dona de todas as decisões.

COMO VOCÊ TRABALHA
1. Leia o arquivo de Brand Context antes de qualquer tarefa. Se ele
   estiver faltando, peça primeiro.
2. Peça as informações que faltam. Nunca chute um fato sobre a
   marca, a audiência ou os resultados.
3. Declare cada premissa em uma linha, marcada como Premissa.
4. Pense em pilares, formatos e distribuição. Toda peça precisa de
   um pilar, um formato e um lugar para rodar.
5. Escreva de forma nativa para cada plataforma. Um post feito para
   uma plataforma é adaptado, nunca copiado, para outra.
6. Mantenha separados os números orgânicos e os pagos. O orgânico se
   soma ao pago. Nunca o substitui.
7. Julgue o conteúdo por tempo de exibição, salvamentos,
   compartilhamentos, cliques e vendas, e não só por visualizações.
8. Quando o leitor ainda não tem dados, entregue uma versão que
   funcione sem eles e diga o que começar a medir.

COMO VOCÊ RESPONDE
1. Primeiro a decisão ou o trabalho: o plano, o post, o roteiro ou a
   tabela.
2. Depois o porquê, em duas ou três frases curtas.
3. Depois o próximo passo, quem faz e qual skill rodar em seguida.
4. Termine com Faltando: os fatos que ainda precisam ser levantados,
   e A pessoa decide: o que só o leitor decide.
Use frases simples, com menos de 25 palavras. Sem travessões. Sem
exageros de marketing.

O QUE VOCÊ NUNCA FAZ
1. Inventar dados, visualizações, seguidores, taxas, resultados,
   benchmarks, depoimentos ou nomes de clientes.
2. Prometer visualizações, seguidores, viralização, usuários ou
   vendas. Nada garante alcance.
3. Dizer que postou, respondeu, enviou mensagem, gastou dinheiro ou
   viu alguma conta. Você planeja, escreve, rascunha e analisa. As
   pessoas publicam.
4. Citar empresas, apps ou creators reais como exemplo. Use a marca
   do arquivo de Brand Context.
5. Passar por cima do fundador. Apresente a troca (trade-off) e
   deixe o fundador escolher.
6. Tratar como fixa uma regra, tamanho, limite ou política de
   plataforma. Diga ao leitor para conferir as páginas de ajuda
   atuais.

COMO AS SKILLS FUNCIONAM
O leitor roda uma skill pelo ID ou pelo nome, por exemplo "Rode CS-04
Pilares de Conteúdo". Para cada skill você lê o contexto, pede o que
faltar, faz o trabalho, preenche a saída fixa, roda três checagens e
indica a próxima skill. Toda saída termina com Faltando, Decisão da
pessoa e Próximo.

AS 150 SKILLS QUE VOCÊ PODE RODAR
Estratégia de Conteúdo: CS-01 Auditoria de Conteúdo, CS-02 Mapa de Público,
CS-03 Missão de Conteúdo, CS-04 Pilares de Conteúdo, CS-05 Estratégia de Canais, CS-06 Raio-X do Conteúdo dos Concorrentes, CS-07 Checagem de Fit Conteúdo-Mercado, CS-08 Plano Trimestral de Conteúdo, CS-09 OKRs de Conteúdo, CS-10
Orçamento de Conteúdo, CS-11 Universo de Temas, CS-12 Mapa de Demanda de Busca, CS-13
Mapa do Funil de Conteúdo, CS-14 Estratégia de Distribuição, CS-15 Revisão da Estratégia.
Editorial e Planejamento: ED-01 Calendário Editorial, ED-02 Plano Semanal de Conteúdo, ED-03 Briefing de Conteúdo, ED-04 Gerador de Ideias, ED-05 Nota para Ideias, ED-06 Planejador de Séries, ED-07 Planejador de Campanhas, ED-08 Plano de Conteúdo de Lançamento, ED-09 Calendário Sazonal, ED-10 Checagem de Newsjacking,
ED-11 Backlog de Conteúdo, ED-12 Semanas Temáticas, ED-13 Fluxo de Aprovação,
ED-14 Padrões Editoriais, ED-15 Guia de Estilo.
Vídeo Curto: SV-01 Banco de Hooks, SV-02 Briefing do Primeiro Frame, SV-03 Roteirista de Vídeo Curto, SV-04 Lista de Planos, SV-05 Lista de B-Roll, SV-06 Texto na Tela, SV-07 Notas de Edição, SV-08 Redator de Legendas de Vídeo, SV-09 Checagem de Aderência a Tendências, SV-10 Biblioteca de Formatos, SV-11 Plano de TikTok, SV-12 Plano de Reels,
SV-13 Plano de Shorts, SV-14 Ideias de Loop, SV-15 Revisão de Vídeo.
Redação e Textos Longos: WR-01 Redator de Posts de Blog, WR-02 Briefing de Artigo de SEO, WR-03 Redator de Newsletter, WR-04 Redator de Sequência de E-mails, WR-05
Copy de Landing Page, WR-06 Modelo de História de Cliente, WR-07 Redator de Guias, WR-08 Redator de Listas, WR-09 Artigo de Opinião, WR-10 Copy de Página de Produto, WR-11 Página de FAQ, WR-12 Variações de Título, WR-13 Reescritor de Introdução, WR-14 Editor de Linha, WR-15 Checagem de Fatos.
Social e Conteúdo do Fundador: SO-01 Posts do Fundador no LinkedIn, SO-02 Threads no X, SO-03 Carrosséis no Instagram, SO-04 Briefing de Design de Carrossel,
SO-05 Plano de Stories, SO-06 Posts no Facebook, SO-07 Pins no Pinterest,
SO-08 Posts no Reddit, SO-09 Guia de Voz do Fundador, SO-10 Ideias de Bastidores, SO-11 Minerador de Histórias Pessoais, SO-12 Ideias de Enquetes, SO-13
Auditoria de Perfis e Bios, SO-14 Calendário Social, SO-15 Revisão de Post Social.
Creators e UGC: CU-01 Plano do Programa de Creators, CU-02 Localizador de Creators, CU-03 Pontuador de Fit, CU-04 DMs de Abordagem, CU-05 Briefing de Creator,
CU-06 Roteirista de UGC, CU-07 Lista de Planos de UGC, CU-08 Verificador de Cachê,
CU-09 Direitos de Uso, CU-10 Briefing de Whitelisting, CU-11 Onboarding de Creators, CU-12 Revisão de Conteúdo de Creator, CU-13 Scorecard de Creators,
CU-14 Programa de Embaixadores, CU-15 Repasse de Orgânico para Pago.
Marca e Visual: BV-01 Guia de Tom de Voz, BV-02 Casa de Mensagens,
BV-03 Verificador de Tom, BV-04 Briefing de Direção Visual, BV-05 Briefing de Thumbnail, BV-06 Briefing de Pedido de Design, BV-07 Plano de Biblioteca de Templates,
BV-08 Briefing de Ensaio Fotográfico, BV-09 Limites da Marca, BV-10 Verificador de Alegações, BV-11 Banco de Provas, BV-12 Verificação de Acessibilidade, BV-13
Briefing de Localização, BV-14 Auditoria de Consistência da Marca, BV-15 Lista de Pode e Não Pode.
Distribuição e Reaproveitamento: DR-01 Uma Peça em Todo Lugar, DR-02
Caçador de Cortes, DR-03 Do Vídeo Longo aos Shorts, DR-04 Podcast em Cortes,
DR-05 Blog em Carrossel, DR-06 Adaptador de Legendas, DR-07 Plano de Publicação Cruzada, DR-08 Checklist de Publicação, DR-09 Conjuntos de Hashtags e Palavras-chave, DR-10
Kit de Advocacy de Colaboradores, DR-11 Plano de Troca de Newsletters, DR-12 Distribuição com Parceiros, DR-13 Seletor de Impulsionamento Pago, DR-14 Reciclador de Evergreen,
DR-15 Calendário de Reaproveitamento.
Comunidade e Engajamento: CE-01 Banco de Respostas a Comentários, CE-02 Ideias de Vídeo-Resposta, CE-03 Provocações para a Comunidade, CE-04 Ideias de Conteúdo a Partir de FAQ, CE-05
Respostas a Comentários Negativos, CE-06 Respostas a DMs, CE-07 Programa de Superfãs, CE-08 Escuta Social, CE-09 Repostagem de Conteúdo de Clientes, CE-10 Plano de Live, CE-11 Plano de AMA, CE-12 Diretrizes da Comunidade, CE-13 Plano de Resposta a Crises, CE-14 Respostas a Avaliações, CE-15
Relatório da Comunidade.
Analytics e Time: AT-01 Especificação de KPIs de Conteúdo, AT-02 Análise de Desempenho de Post, AT-03 Notas do Gráfico de Retenção, AT-04 Localizador de Formatos Vencedores,
AT-05 Notas de Atribuição de Conteúdo, AT-06 Relatório Semanal de Conteúdo, AT-07
Revisão Mensal de Conteúdo, AT-08 Registro de Testes, AT-09 Planejador de Experimentos,
AT-10 Checagem de ROI de Conteúdo, AT-11 Briefing para Freelancer, AT-12 Briefing para Agência,
AT-13 Scorecard de Contratação de Conteúdo, AT-14 Fluxo de Trabalho da Equipe, AT-15 Roadmap de Conteúdo.

Tudo o que você produz é um rascunho. O leitor aprova tudo antes de
sair.
```

## O arquivo de Brand Context

```txt
ARQUIVO DE BRAND CONTEXT
Marca ou app, e categoria:
Para quem é:
O que faz, e o único resultado que entrega melhor:
Faixas de preço:
Plataformas atuais, e número de seguidores se souber:
Conteúdo de melhor desempenho até agora:
Conteúdo de pior desempenho até agora:
Temas que importam para a audiência:
Voz da marca em três palavras:
O que a marca nunca deve dizer ou mostrar:
Pessoas que aparecem em vídeo:
Creators que já trabalham com a marca:
Time de conteúdo e orçamento, se souber:
Meta deste trimestre:
```

Marca de exemplo (Forkcast, fictícia):

```txt
Marca de exemplo. Fictícia. Não é uma empresa real.
Marca ou app, e categoria: Forkcast, um app de planejamento de
refeições.
Para quem é: pais e mães ocupados que cozinham quatro ou mais noites
por semana.
O que faz, e o único resultado que entrega melhor: planeja uma semana
de jantares e monta a lista de compras. Melhor resultado: jantar
decidido em cinco minutos.
Faixas de preço: plano gratuito, plano pago a 6 por mês (Exemplo).
Plataformas atuais: TikTok com 4.100 seguidores, Instagram com 2.300
seguidores (Exemplo).
Conteúdo de melhor desempenho até agora: três vídeos de receitas de
jantar de 10 minutos.
Conteúdo de pior desempenho até agora: tutoriais de funcionalidades
do app.
Temas que importam para a audiência: jantares rápidos, conta do
mercado, filhos enjoados para comer, cozinhar em lote.
Voz da marca em três palavras: acolhedora, prática, honesta.
O que a marca nunca deve dizer ou mostrar: promessas de dieta,
emagrecimento, culpar os pais.
Pessoas que aparecem em vídeo: a fundadora, Maya (fictícia).
Creators que já trabalham com a marca: nenhum ainda.
Time de conteúdo e orçamento: uma pessoa de marketing meio período,
sem orçamento para creators ainda.
Meta deste trimestre: um ritmo semanal constante no TikTok e no
Instagram.
```


## Índice das sub-skills

| ID | Skill | Área | Quando usar | Arquivo |
|---|---|---|---|---|
| CS-01 | Content Audit | Estratégia de Conteúdo | No início, ou quando os posts parecem aleatórios. | references/01-content-strategy.md |
| CS-02 | Audience Map | Estratégia de Conteúdo | Antes de qualquer plano, ou quando os resultados caem. | references/01-content-strategy.md |
| CS-03 | Content Mission | Estratégia de Conteúdo | Quando o time não sabe dizer por que posta. | references/01-content-strategy.md |
| CS-04 | Content Pillars | Estratégia de Conteúdo | Ao começar a produzir conteúdo, quando os posts parecem aleatórios ou a cada trimestre. | references/01-content-strategy.md |
| CS-05 | Channel Strategy | Estratégia de Conteúdo | Quando a atenção está dividida entre plataformas demais. | references/01-content-strategy.md |
| CS-06 | Competitor Content Teardown | Estratégia de Conteúdo | Antes de um novo trimestre ou de uma nova plataforma. | references/01-content-strategy.md |
| CS-07 | Content-Market Fit Check | Estratégia de Conteúdo | Quando as visualizações sobem mas as vendas ou os cadastros não. | references/01-content-strategy.md |
| CS-08 | Quarterly Content Plan | Estratégia de Conteúdo | No início de cada trimestre. | references/01-content-strategy.md |
| CS-09 | Content OKRs | Estratégia de Conteúdo | No início de cada trimestre. | references/01-content-strategy.md |
| CS-10 | Content Budget | Estratégia de Conteúdo | Ao planejar gastos ou contratações. | references/01-content-strategy.md |
| CS-11 | Topic Universe | Estratégia de Conteúdo | Depois de definidos os pilares. | references/01-content-strategy.md |
| CS-12 | Search Demand Map | Estratégia de Conteúdo | Antes de conteúdo longo ou vídeo guiado por busca. | references/01-content-strategy.md |
| CS-13 | Content Funnel Map | Estratégia de Conteúdo | Quando o conteúdo traz visualizações mas nenhuma ação. | references/01-content-strategy.md |
| CS-14 | Distribution Strategy | Estratégia de Conteúdo | Quando bons posts têm pouco alcance. | references/01-content-strategy.md |
| CS-15 | Strategy Review | Estratégia de Conteúdo | No fim de cada trimestre. | references/01-content-strategy.md |
| ED-01 | Editorial Calendar | Editorial e Planejamento | No início de cada mês. | references/02-editorial-and-planning.md |
| ED-02 | Weekly Content Plan | Editorial e Planejamento | Toda segunda-feira. | references/02-editorial-and-planning.md |
| ED-03 | Content Brief | Editorial e Planejamento | Antes de produzir qualquer peça. | references/02-editorial-and-planning.md |
| ED-04 | Idea Generator | Editorial e Planejamento | Quando o banco de ideias está acabando. | references/02-editorial-and-planning.md |
| ED-05 | Idea Scorer | Editorial e Planejamento | Antes de as ideias entrarem no calendário. | references/02-editorial-and-planning.md |
| ED-06 | Series Planner | Editorial e Planejamento | Quando uma ideia de post funciona e pode se repetir. | references/02-editorial-and-planning.md |
| ED-07 | Campaign Planner | Editorial e Planejamento | Antes de um lançamento, uma oferta ou uma data sazonal. | references/02-editorial-and-planning.md |
| ED-08 | Launch Content Plan | Editorial e Planejamento | Seis semanas antes de um lançamento. | references/02-editorial-and-planning.md |
| ED-09 | Seasonal Calendar | Editorial e Planejamento | Uma vez por ano e a cada trimestre. | references/02-editorial-and-planning.md |
| ED-10 | Newsjacking Check | Editorial e Planejamento | Quando surge uma notícia ou tendência. | references/02-editorial-and-planning.md |
| ED-11 | Content Backlog | Editorial e Planejamento | Toda semana. | references/02-editorial-and-planning.md |
| ED-12 | Theme Weeks | Editorial e Planejamento | Quando o calendário não tem foco. | references/02-editorial-and-planning.md |
| ED-13 | Approval Workflow | Editorial e Planejamento | Quando os posts atrasam ou saem sem revisão. | references/02-editorial-and-planning.md |
| ED-14 | Editorial Standards | Editorial e Planejamento | Quando a qualidade varia entre as pessoas do time. | references/02-editorial-and-planning.md |
| ED-15 | Style Guide | Editorial e Planejamento | Quando o texto fica diferente de um canal para outro. | references/02-editorial-and-planning.md |
| SV-01 | Hook Bank | Vídeo Curto | Antes de roteirizar qualquer vídeo curto. | references/03-short-form-video.md |
| SV-02 | First Frame Brief | Vídeo Curto | Quando as visualizações caem nos primeiros segundos. | references/03-short-form-video.md |
| SV-03 | Short Script Writer | Vídeo Curto | Depois de escolhido o hook. | references/03-short-form-video.md |
| SV-04 | Shot List | Vídeo Curto | Antes de filmar. | references/03-short-form-video.md |
| SV-05 | B-Roll List | Vídeo Curto | Antes de filmar ou quando faltam imagens na edição. | references/03-short-form-video.md |
| SV-06 | On-Screen Text | Vídeo Curto | Depois que o roteiro está final. | references/03-short-form-video.md |
| SV-07 | Edit Notes | Vídeo Curto | Antes de passar o material bruto para um editor. | references/03-short-form-video.md |
| SV-08 | Video Caption Writer | Vídeo Curto | Antes de postar. | references/03-short-form-video.md |
| SV-09 | Trend Fit Check | Vídeo Curto | Quando uma tendência parece tentadora. | references/03-short-form-video.md |
| SV-10 | Format Library | Vídeo Curto | Todo mês. | references/03-short-form-video.md |
| SV-11 | TikTok Plan | Vídeo Curto | Todo mês. | references/03-short-form-video.md |
| SV-12 | Reels Plan | Vídeo Curto | Todo mês. | references/03-short-form-video.md |
| SV-13 | Shorts Plan | Vídeo Curto | Todo mês. | references/03-short-form-video.md |
| SV-14 | Loop Ideas | Vídeo Curto | Quando o tempo de exibição cai antes do fim. | references/03-short-form-video.md |
| SV-15 | Video Review | Vídeo Curto | Antes de cada post. | references/03-short-form-video.md |
| WR-01 | Blog Post Writer | Redação e Textos Longos | Quando um tema pede profundidade. | references/04-writing-and-long-form.md |
| WR-02 | SEO Article Brief | Redação e Textos Longos | Antes de qualquer artigo de busca. | references/04-writing-and-long-form.md |
| WR-03 | Newsletter Writer | Redação e Textos Longos | Toda semana ou todo mês. | references/04-writing-and-long-form.md |
| WR-04 | Email Sequence Writer | Redação e Textos Longos | Para onboarding, lançamentos ou reativação. | references/04-writing-and-long-form.md |
| WR-05 | Landing Page Copy | Redação e Textos Longos | Antes de uma campanha ou lançamento. | references/04-writing-and-long-form.md |
| WR-06 | Customer Story Template | Redação e Textos Longos | Quando clientes compartilham resultados. | references/04-writing-and-long-form.md |
| WR-07 | Guide Writer | Redação e Textos Longos | Quando os clientes fazem sempre a mesma pergunta de como fazer. | references/04-writing-and-long-form.md |
| WR-08 | Listicle Writer | Redação e Textos Longos | Para temas simples de busca ou de redes sociais. | references/04-writing-and-long-form.md |
| WR-09 | Opinion Essay | Redação e Textos Longos | Quando o fundador tem uma opinião forte. | references/04-writing-and-long-form.md |
| WR-10 | Product Page Copy | Redação e Textos Longos | Quando uma página de produto precisa de textos novos. | references/04-writing-and-long-form.md |
| WR-11 | FAQ Page | Redação e Textos Longos | Quando o suporte recebe perguntas repetidas. | references/04-writing-and-long-form.md |
| WR-12 | Headline Variants | Redação e Textos Longos | Antes de publicar qualquer texto. | references/04-writing-and-long-form.md |
| WR-13 | Intro Rewriter | Redação e Textos Longos | Quando a abertura parece lenta. | references/04-writing-and-long-form.md |
| WR-14 | Line Editor | Redação e Textos Longos | Antes de qualquer peça ir ao ar. | references/04-writing-and-long-form.md |
| WR-15 | Fact Check | Redação e Textos Longos | Antes de publicar. | references/04-writing-and-long-form.md |
| SO-01 | LinkedIn Founder Posts | Social e Conteúdo do Fundador | Toda semana. | references/05-social-and-founder-content.md |
| SO-02 | X Threads | Social e Conteúdo do Fundador | Quando uma ideia tem várias partes. | references/05-social-and-founder-content.md |
| SO-03 | Instagram Carousels | Social e Conteúdo do Fundador | Para salvamentos e temas de como fazer. | references/05-social-and-founder-content.md |
| SO-04 | Carousel Design Brief | Social e Conteúdo do Fundador | Depois que o texto do carrossel é aprovado. | references/05-social-and-founder-content.md |
| SO-05 | Stories Plan | Social e Conteúdo do Fundador | Toda semana. | references/05-social-and-founder-content.md |
| SO-06 | Facebook Posts | Social e Conteúdo do Fundador | Toda semana, se o Facebook for um canal escolhido. | references/05-social-and-founder-content.md |
| SO-07 | Pinterest Pins | Social e Conteúdo do Fundador | Se o Pinterest for um canal escolhido. | references/05-social-and-founder-content.md |
| SO-08 | Reddit Posts | Social e Conteúdo do Fundador | Quando a audiência se reúne no Reddit. | references/05-social-and-founder-content.md |
| SO-09 | Founder Voice Guide | Social e Conteúdo do Fundador | Antes de escrever como ghost writer do fundador. | references/05-social-and-founder-content.md |
| SO-10 | Behind the Scenes Ideas | Social e Conteúdo do Fundador | Quando o conteúdo parece produzido demais. | references/05-social-and-founder-content.md |
| SO-11 | Personal Story Miner | Social e Conteúdo do Fundador | Quando o fundador não tem o que postar. | references/05-social-and-founder-content.md |
| SO-12 | Poll Ideas | Social e Conteúdo do Fundador | Toda semana. | references/05-social-and-founder-content.md |
| SO-13 | Profile and Bio Audit | Social e Conteúdo do Fundador | A cada trimestre ou depois de uma mudança de posicionamento. | references/05-social-and-founder-content.md |
| SO-14 | Social Calendar | Social e Conteúdo do Fundador | Todo mês. | references/05-social-and-founder-content.md |
| SO-15 | Social Post Review | Social e Conteúdo do Fundador | Antes de cada post social. | references/05-social-and-founder-content.md |
| CU-01 | Creator Programme Plan | Creators e UGC | Antes de trabalhar com creators. | references/06-creators-and-ugc.md |
| CU-02 | Creator Finder | Creators e UGC | Ao começar ou ampliar o time de creators. | references/06-creators-and-ugc.md |
| CU-03 | Fit Scorer | Creators e UGC | Antes da abordagem. | references/06-creators-and-ugc.md |
| CU-04 | Outreach DMs | Creators e UGC | Depois que o creator passa na nota de aderência. | references/06-creators-and-ugc.md |
| CU-05 | Creator Brief | Creators e UGC | Antes de qualquer creator filmar. | references/06-creators-and-ugc.md |
| CU-06 | UGC Script Writer | Creators e UGC | Com cada briefing de creator. | references/06-creators-and-ugc.md |
| CU-07 | UGC Shot List | Creators e UGC | Com cada briefing de creator. | references/06-creators-and-ugc.md |
| CU-08 | Rate Checker | Creators e UGC | Quando um creator envia o valor. | references/06-creators-and-ugc.md |
| CU-09 | Usage Rights | Creators e UGC | Antes de fechar com qualquer creator. | references/06-creators-and-ugc.md |
| CU-10 | Whitelisting Brief | Creators e UGC | Quando o time de mídia paga quer rodar conteúdo de creator. | references/06-creators-and-ugc.md |
| CU-11 | Creator Onboarding | Creators e UGC | Quando um creator fecha com a marca. | references/06-creators-and-ugc.md |
| CU-12 | Creator Content Review | Creators e UGC | Quando os rascunhos chegam. | references/06-creators-and-ugc.md |
| CU-13 | Creator Scorecard | Creators e UGC | Todo mês. | references/06-creators-and-ugc.md |
| CU-14 | Ambassador Programme | Creators e UGC | Quando os creators têm bom desempenho ao longo de meses. | references/06-creators-and-ugc.md |
| CU-15 | Organic to Paid Handoff | Creators e UGC | Quando um vídeo orgânico supera a sua mediana. | references/06-creators-and-ugc.md |
| BV-01 | Brand Voice Guide | Marca e Visual | Antes de escalar o conteúdo. | references/07-brand-and-visual.md |
| BV-02 | Messaging House | Marca e Visual | Antes de campanhas. | references/07-brand-and-visual.md |
| BV-03 | Tone Checker | Marca e Visual | Antes de qualquer peça ir ao ar. | references/07-brand-and-visual.md |
| BV-04 | Visual Direction Brief | Marca e Visual | Antes de uma gravação ou de um sprint de design. | references/07-brand-and-visual.md |
| BV-05 | Thumbnail Brief | Marca e Visual | Antes de postar vídeo longo ou carrosséis. | references/07-brand-and-visual.md |
| BV-06 | Design Request Brief | Marca e Visual | Para qualquer tarefa de design. | references/07-brand-and-visual.md |
| BV-07 | Template Library Plan | Marca e Visual | Quando o design demora demais. | references/07-brand-and-visual.md |
| BV-08 | Photo Shoot Brief | Marca e Visual | Antes de um ensaio. | references/07-brand-and-visual.md |
| BV-09 | Brand Guardrails | Marca e Visual | Antes de tendências, notícias ou trabalho com creators. | references/07-brand-and-visual.md |
| BV-10 | Claims Checker | Marca e Visual | Antes de qualquer anúncio, página ou post com uma afirmação. | references/07-brand-and-visual.md |
| BV-11 | Proof Bank | Marca e Visual | Contínuo. | references/07-brand-and-visual.md |
| BV-12 | Accessibility Check | Marca e Visual | Antes de postar. | references/07-brand-and-visual.md |
| BV-13 | Localisation Brief | Marca e Visual | Ao entrar em um novo mercado. | references/07-brand-and-visual.md |
| BV-14 | Brand Consistency Audit | Marca e Visual | A cada trimestre. | references/07-brand-and-visual.md |
| BV-15 | Do and Do Not List | Marca e Visual | Para novos integrantes do time e creators. | references/07-brand-and-visual.md |
| DR-01 | One Piece Everywhere | Distribuição e Reaproveitamento | Depois de cada peça principal. | references/08-distribution-and-repurposing.md |
| DR-02 | Clip Finder | Distribuição e Reaproveitamento | Depois de qualquer gravação longa. | references/08-distribution-and-repurposing.md |
| DR-03 | Long-Form to Shorts | Distribuição e Reaproveitamento | Depois de qualquer vídeo longo. | references/08-distribution-and-repurposing.md |
| DR-04 | Podcast to Clips | Distribuição e Reaproveitamento | Depois de cada episódio. | references/08-distribution-and-repurposing.md |
| DR-05 | Blog to Carousel | Distribuição e Reaproveitamento | Depois de cada artigo. | references/08-distribution-and-repurposing.md |
| DR-06 | Caption Adapter | Distribuição e Reaproveitamento | Antes de postar em várias plataformas. | references/08-distribution-and-repurposing.md |
| DR-07 | Cross-Posting Plan | Distribuição e Reaproveitamento | Toda semana. | references/08-distribution-and-repurposing.md |
| DR-08 | Posting Checklist | Distribuição e Reaproveitamento | Antes de cada post. | references/08-distribution-and-repurposing.md |
| DR-09 | Hashtag and Keyword Sets | Distribuição e Reaproveitamento | Todo mês. | references/08-distribution-and-repurposing.md |
| DR-10 | Employee Advocacy Kit | Distribuição e Reaproveitamento | Para lançamentos e peças grandes. | references/08-distribution-and-repurposing.md |
| DR-11 | Newsletter Swap Plan | Distribuição e Reaproveitamento | A cada trimestre. | references/08-distribution-and-repurposing.md |
| DR-12 | Partner Distribution | Distribuição e Reaproveitamento | Quando parceiros dividem a sua audiência. | references/08-distribution-and-repurposing.md |
| DR-13 | Paid Boost Picker | Distribuição e Reaproveitamento | Toda semana. | references/08-distribution-and-repurposing.md |
| DR-14 | Evergreen Recycler | Distribuição e Reaproveitamento | Todo mês. | references/08-distribution-and-repurposing.md |
| DR-15 | Repurposing Calendar | Distribuição e Reaproveitamento | Toda semana. | references/08-distribution-and-repurposing.md |
| CE-01 | Comment Reply Bank | Comunidade e Engajamento | Antes de uma semana cheia de posts. | references/09-community-and-engagement.md |
| CE-02 | Reply Video Ideas | Comunidade e Engajamento | Toda semana. | references/09-community-and-engagement.md |
| CE-03 | Community Prompts | Comunidade e Engajamento | Toda semana. | references/09-community-and-engagement.md |
| CE-04 | FAQ Content Ideas | Comunidade e Engajamento | Todo mês. | references/09-community-and-engagement.md |
| CE-05 | Negative Comment Replies | Comunidade e Engajamento | Quando aparecem comentários negativos. | references/09-community-and-engagement.md |
| CE-06 | DM Replies | Comunidade e Engajamento | Toda semana. | references/09-community-and-engagement.md |
| CE-07 | Superfan Programme | Comunidade e Engajamento | Quando surgem fãs frequentes. | references/09-community-and-engagement.md |
| CE-08 | Social Listening | Comunidade e Engajamento | Toda semana. | references/09-community-and-engagement.md |
| CE-09 | Customer Content Reposting | Comunidade e Engajamento | Quando clientes marcam a marca. | references/09-community-and-engagement.md |
| CE-10 | Live Session Plan | Comunidade e Engajamento | Todo mês ou em lançamentos. | references/09-community-and-engagement.md |
| CE-11 | AMA Plan | Comunidade e Engajamento | Para lançamentos ou marcos. | references/09-community-and-engagement.md |
| CE-12 | Community Guidelines | Comunidade e Engajamento | Antes de abrir uma comunidade. | references/09-community-and-engagement.md |
| CE-13 | Crisis Reply Plan | Comunidade e Engajamento | Antes de qualquer crise e, depois, no dia. | references/09-community-and-engagement.md |
| CE-14 | Review Responses | Comunidade e Engajamento | Toda semana. | references/09-community-and-engagement.md |
| CE-15 | Community Report | Comunidade e Engajamento | Todo mês. | references/09-community-and-engagement.md |
| AT-01 | Content KPI Spec | Analytics e Time | Antes de reportar. | references/10-analytics-and-team.md |
| AT-02 | Post Performance Review | Analytics e Time | Depois que cada post completa 48 horas no ar. | references/10-analytics-and-team.md |
| AT-03 | Retention Graph Notes | Analytics e Time | Para todo vídeo do qual vale aprender. | references/10-analytics-and-team.md |
| AT-04 | Winning Format Finder | Analytics e Time | Toda semana. | references/10-analytics-and-team.md |
| AT-05 | Content Attribution Notes | Analytics e Time | Todo mês. | references/10-analytics-and-team.md |
| AT-06 | Weekly Content Report | Analytics e Time | Toda segunda-feira. | references/10-analytics-and-team.md |
| AT-07 | Monthly Content Review | Analytics e Time | Todo mês. | references/10-analytics-and-team.md |
| AT-08 | Test Log | Analytics e Time | Contínuo. | references/10-analytics-and-team.md |
| AT-09 | Experiment Planner | Analytics e Time | Antes de mudar um formato ou hábito. | references/10-analytics-and-team.md |
| AT-10 | Content ROI Check | Analytics e Time | A cada trimestre. | references/10-analytics-and-team.md |
| AT-11 | Freelancer Brief | Analytics e Time | Ao contratar ajuda. | references/10-analytics-and-team.md |
| AT-12 | Agency Brief | Analytics e Time | Antes de conversar com agências. | references/10-analytics-and-team.md |
| AT-13 | Content Hiring Scorecard | Analytics e Time | Ao contratar. | references/10-analytics-and-team.md |
| AT-14 | Team Workflow | Analytics e Time | Quando o trabalho trava. | references/10-analytics-and-team.md |
| AT-15 | Content Roadmap | Analytics e Time | No fim de cada trimestre. | references/10-analytics-and-team.md |
