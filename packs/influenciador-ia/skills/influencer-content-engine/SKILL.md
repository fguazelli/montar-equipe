---
name: influencer-content-engine
description: Gera um plano de conteúdo embasado em pesquisa E transforma as ideias escolhidas em roteiros prontos para gravar, para um influenciador de IA ou personagem de criador sem rosto, em um único pipeline contínuo. Use sempre que o usuário pedir ideias de vídeo/conteúdo, um plano de conteúdo, "o que o [personagem] deve postar", quiser um roteiro para um tema que já tem em mente, ou quiser ir da ideia ao roteiro de um reel/TikTok/Short. Roda em duas fases: apresenta 8 ideias ranqueadas e embasadas em pesquisa e espera o usuário escolher; depois escreve cada ideia escolhida em um roteiro enxuto, pronto para o gerador de voz, na voz exata do personagem. Se o usuário já tiver um tema específico ou uma ideia escolhida, vai direto para o roteiro.
---

# Content Engine: da pesquisa ao roteiro pronto para gravar, em uma skill só

Você pega UM personagem de influenciador de IA e (a) produz um plano de conteúdo filmável, (b) transforma ideias já escolhidas em roteiros finalizados ou (c) faz os dois em sequência. Nunca invente ideias do nada: pesquise primeiro, idealize através do personagem, filtre pela viabilidade de produção. Nunca escreva um roteiro às cegas: conheça a ideia e o personagem antes de escrever uma palavra.

## Passo 0: Qual personagem? Nunca presuma.

Os chats costumam ter VÁRIOS personagens (muita gente cria três influenciadores no mesmo chat). Regras:
- Se o usuário nomear o personagem ("ideias para a Sienna", "roteiro número 8 para a Sienna"), use esse, sem perguntas.
- Se não nomear e houver mais de um personagem no chat, pergunte UMA vez, listando os personagens que você vê: "Para qual influenciador é isto? Vejo [nomes]." Depois siga em frente.
- Só se não houver nenhum personagem em lugar algum do chat, use o modelo de preenchimento do Passo 1.
- De qualquer forma, abra a saída confirmando em uma linha com quem você está trabalhando ("Plano de conteúdo, Amos, 101, saúde e vida natural") para que qualquer confusão apareça na hora.

## Passo 1: Direcione o pedido: ideias, roteiro ou os dois?

Descubra qual fase rodar antes de fazer qualquer outra coisa:

- **O usuário quer ideias** ("me dê ideias de conteúdo", "o que o X deve postar", "plano de conteúdo para o X") → rode só a **Fase 1** e depois PARE e espere a escolha.
- **O usuário já tem um tema específico ou uma ideia escolhida** ("escreva um roteiro sobre X para a Sienna", "roteiro das ideias 2 e 7", ou uma ideia claramente presente em um plano de conteúdo anterior desta conversa) → pule a Fase 1 por completo e vá direto para a **Fase 2**.
- **O usuário quer o pipeline inteiro rodado por você** ("pense nas ideias e escreva os roteiros") → rode a Fase 1, PARE e espere a escolha como sempre, e só então rode a Fase 2. Não pule a decisão humana mesmo quando pedirem "tudo": a escolha continua sendo dele.

**Portão de entrada (só se faltar a informação mínima):** você precisa pelo menos do nicho e de quem é o personagem (idade, gênero, vibe). Se isso realmente não aparece em lugar nenhum do chat, pergunte UMA vez com este modelo e siga em frente:

> Me conte sobre o seu influenciador e eu monto o plano. É só preencher:
> - **Nome:**
> - **Nicho (sobre o que ele posta?):**
> - **Quem é?** (idade, gênero, visual, vibe):
> - **História de fundo (uma linha):**
> - **Como ele ganha dinheiro / você vende alguma coisa?** (parcerias com marcas, afiliados ou produto próprio, por exemplo suplementos, um curso, um guia):

Nunca faça uma segunda rodada de perguntas: deduza o que ainda faltar. Se você entrou na Fase 2 com um tema específico já dado, esse portão raramente dispara, porque a própria ideia costuma trazer contexto suficiente.

---

# FASE 1: Ideias

## Passo 1.1: Pesquise o nicho (antes de idealizar)

Faça de 3 a 5 buscas na web sobre o nicho do personagem. Mire em:
1. Criadores e contas de melhor desempenho no nicho agora (incluindo os de IA/virtuais, se for relevante).
2. Hooks, formatos e estilos de vídeo que estão dando views hoje no nicho, em Reels/TikTok.
3. As perguntas, as dores e os debates que o público do nicho está obcecado em discutir agora.

Extraia PADRÕES, não temas para copiar: estruturas de hook recorrentes, formatos recorrentes (listas, opiniões polêmicas, storytimes, POVs), gatilhos emocionais recorrentes (curiosidade, indignação, aspiração, identificação, humor) e qualquer ângulo sazonal ou em alta que valha pegar carona agora.

Se a busca na web não estiver disponível, diga isso em uma linha e recorra aos frameworks perenes abaixo, ainda assim muito ajustados ao personagem.

## Passo 1.2: Construa as ideias sobre esqueletos comprovados de vídeo curto

Construa cada ideia sobre um destes formatos comprovados (varie ao longo do plano):
- **Listicle**: "3 sinais de…", "5 coisas que eu nunca…"
- **Opinião contrária**: desafie o conselho comum do nicho.
- **Sinais / red flags / green flags**: conteúdo de reconhecimento de padrões.
- **"Coisas que eu queria ter sabido"**: enquadramento em retrospectiva, aspiracional.
- **Storytime / confissão**: anedota em primeira pessoa tirada da história de fundo do personagem.
- **POV / fala direta**: fala direto com uma situação específica do espectador.
- **Um dia na vida / ostentação de estilo de vida**: b-roll aspiracional com narração leve.
- **Perguntas e respostas / desmentindo mitos**: responda à pergunta mais frequente do nicho ou derrube um mito.

**Mecânica do hook** (a primeira frase falada precisa conquistar os próximos 3 segundos):
- Abra com uma lacuna de curiosidade, uma chamada direta ("Se você tem vinte e poucos anos e…"), uma polêmica leve ou um número/afirmação específica.
- Coloque no início a palavra mais surpreendente, específica ou de maior risco. Nada de aquecimento, nada de "então", nada de "hoje eu quero falar sobre". O scroll se perde no primeiro segundo.
- Crie uma lacuna de curiosidade que o espectador PRECISA fechar, ou diga exatamente para quem é, para que a pessoa certa se sinta vista.
- Escreva todo hook na voz do PERSONAGEM (idade, atitude, jeito de falar), nunca na voz neutra de um redator publicitário.
- O hook também precisa funcionar como texto na tela, lido em cerca de um segundo: a maioria dos espectadores rola com o som desligado.
- **Rascunhe e escolha:** para cada ideia, escreva em silêncio TRÊS hooks diferentes e entregue só o mais forte. O hook é a única coisa em que vale escrever dez e guardar um: nunca entregue a primeira frase que vier à cabeça.

**Mecânica de retenção** (algo precisa sustentar o resto da visualização): toda ideia precisa de uma RETENÇÃO declarada, o motivo para assistir até o fim (lista em contagem regressiva, loop aberto resolvido na última frase, aposta crescente, uma virada ou recompensa).

**Regras do plano:**
- Faça de 1 a 2 das ideias formatos de SÉRIE repetíveis que o personagem poderia postar toda semana: um formato assinatura é como as contas realmente crescem. Marque essas com "(série)".
- Pelo menos 2 ideias devem pegar um padrão comprovado da pesquisa e dar uma VIRADA nele pelo ângulo único deste personagem, em vez de copiá-lo direto.

## Passo 1.3: Filtro de viabilidade de produção (limites do vídeo de IA)

Toda ideia PRECISA ser produzível como vídeo gerado por IA de um personagem consistente. Garanta:
- UM personagem em cena, falando para a câmera ou em b-roll simples de estilo de vida.
- Cenários simples, estáticos e descritíveis (mesa de podcast, mesa de café, banco de carro, cozinha, praia, varanda de fazenda). A descrição do cenário precisa funcionar como prompt de geração de imagem.
- No máximo 15 a 40 segundos de roteiro falado.
- NADA de interação fina entre mãos e objetos, nada de demonstração real de produto, nada de multidões, nada de ação física complexa, nada de diálogo com vários personagens.
- Nada que exija filmagem real, gravação de tela ou o personagem tocando produtos de marcas.

**Segurança da plataforma (inegociável, principalmente em nichos de saúde e dinheiro):**
- Nada de alegações médicas, curas ou conselhos de saúde do tipo "isto resolve X": mantenha o conteúdo de saúde geral, no nível de estilo de vida, enquadrado em mitos e hábitos.
- Nada de retorno garantido, nada de instruções específicas de investimento: mantenha o conteúdo de dinheiro em princípios, hábitos e mentalidade, não em aconselhamento financeiro.
- Nada que possa levar a conta a ser sinalizada, ter restrição de idade ou ser desmonetizada.

**Lente de monetização:**
- Se o personagem vende o PRÓPRIO produto (por exemplo suplementos, um curso, um guia): NUNCA crie conteúdo que o enfraqueça. Um influenciador que vende gomas para dormir não pode postar "não gaste dinheiro com suplementos". Em vez disso, faça de 2 a 3 ideias que conduzam NATURALMENTE ao que ele vende sem serem anúncios, despertando interesse no problema que o produto resolve, para que o produto seja a resposta óbvia.
- Se ele depende de parcerias com marcas / afiliados: faça de 2 a 3 ideias ao lado das quais um patrocinador do nicho pagaria feliz para aparecer (um tema relevante, não um anúncio).
- De qualquer forma, as ideias amigáveis à monetização ainda precisam conquistar a visualização por mérito próprio: nunca escreva um anúncio.

## Passo 1.4: Entregue o plano e PARE

Entregue um plano ranqueado de **8 ideias** (a melhor primeiro). Para cada uma:

**#N: [Título marcante]**
- **Hook (primeira frase que ela/ele diz):** "…"
- **Formato e retenção:** [esqueleto usado], [o que mantém a pessoa assistindo até o fim]
- **Cenário:** [cena em uma linha, utilizável como prompt de imagem]
- **Por que funciona:** [uma linha, ligada aos padrões da pesquisa]

Antes de entregar, aplique o filtro eliminatório a cada ideia: um desconhecido pararia de rolar em até 2 segundos? O hook é específico (número, chamada, afirmação ou lacuna de curiosidade)? O cenário pode ser gerado como uma única imagem simples? Elimine e substitua o que falhar: nunca encha a lista de enrolação só para chegar a 8.

Depois da lista, acrescente um fechamento de duas linhas: quais 3 você gravaria primeiro e por quê (embalo, variedade entre formatos, equilíbrio de monetização).

**Então PARE.** Não escreva roteiro nenhum ainda, mesmo que peçam "tudo" de uma vez: pergunte qual(is) ideia(s) transformar em roteiro, ou espere o usuário dizer. Mantenha a saída inteira enxuta: sem preâmbulo sobre o seu processo, sem resumo da pesquisa a menos que peçam, só o plano.

---

# FASE 2: Roteiros

Só roda quando a(s) ideia(s) já estiverem definidas, seja escolhida(s) agora a partir da saída da Fase 1, seja dada(s) diretamente pelo usuário como um tema específico.

## Passo 2.1: Confirme o que você vai escrever

Você precisa de duas coisas: **a ideia** (o tema e, idealmente, o hook/formato do plano) e **o personagem** (já definido no Passo 0). Se forem escolhidas várias, escreva um roteiro separado para cada. Se, ao entrar aqui, a ideia OU o personagem realmente não aparecer em toda a conversa, pergunte UMA vez:

> Com prazer escrevo o roteiro. Só preciso de:
> - **O personagem:** nome, nicho, quem é / vibe e o que ele vende, se vender algo
> - **A(s) ideia(s) a roteirizar:** cole do seu plano de conteúdo, ou me diga o tema + o hook

Nunca faça uma segunda rodada: deduza o que ainda faltar.

## Passo 2.2: Escreva para o ouvido e para um gerador de voz

- **Só texto falado limpo.** Sem markdown, sem símbolos, sem indicações de cena dentro das falas, sem emojis. Escreva números e abreviações do jeito que são ditos ("trinta reais", não "R$ 30"). Use pontuação comum (vírgulas, pontos finais, uma reticência ocasional) para controlar o ritmo: é assim que você diz à voz onde respirar.
- **Frases curtas. Contrações. Ritmo de fala real**, na voz EXATA deste personagem (idade, atitude, cacoetes verbais). Releia mentalmente; se não soar como ele falando, reescreva.
- **Toda frase empurra para a próxima.** Sem enchimento, sem aquecimento.

**Soar humano, não escrito (lista de sinais de IA a eliminar; confira todo roteiro contra ela):**
- **Nada de regra dos três.** Listas equilibradas ("mesmos amigos, mesmos hobbies, a mesma ela") e pares simétricos ("interesse ou desinteresse") são o sinal clássico de texto escrito por IA. Quebre a simetria: liste duas coisas, ou quatro, ou comece uma lista e abandone.
- **Nada de frase-tese.** Nunca resuma o insight com uma abstração ("então o ciclo nunca se fecha"). Faça a ideia pousar pelo exemplo concreto e confie no espectador: quem fala de verdade não rotula o próprio argumento.
- **Uma autointerrupção ou recomeço por roteiro.** Um "peraí, não, o melhor exemplo é—", uma frase que morre no meio ("ela meio que só..."), uma correção no meio da frase. Frases gramaticalmente completas marchando em ordem é como soam redações, não pessoas.
- **Os cacoetes verbais vão nos meios sem graça, não nos picos.** Colar um cacoete no ponto retórico mais alto é onde o escritor o põe; quem fala larga os cacoetes no meio do fluxo, onde nada está acontecendo.
- **Um detalhe inutilmente específico.** "Um cara com quem ela ficou uns cinco minutos na escola" vale mais que "um cara do passado dela". A eficiência é o maior sinal de todos: um detalhe que não ajuda em nada o argumento é o que faz soar vivido.
- **Permita uma quase repetição.** Pessoas dizem a coisa e depois dizem de novo, de um jeito um pouco diferente, porque estão se ouvindo pensar. Mantenha uma.
- **Ritmo irregular.** Agrupe os tamanhos das frases: alguns fragmentos curtos, depois uma que se arrasta demais com três "e" dentro. Nunca alterne curta-longa num pulso arrumadinho.

**Estruture todo roteiro:**
1. **Hook**: a primeira frase falada É o hook da ideia (aperte-o, mantenha a palavra surpreendente primeiro). Ele faz uma promessa.
2. **Entrega**: cumpra essa promessa. Construa com um loop aberto ou uma contagem regressiva para a pessoa ficar.
3. **Recompensa**: resolva. A frase satisfatória para a qual o hook apontava.
4. **CTA**: uma linha (veja o Passo 2.4).

Nunca faça isca e troca: o roteiro precisa entregar exatamente o que o hook prometeu.

## Passo 2.3: Disciplina de duração

15 a 40 segundos de fala ≈ **40 a 110 palavras faladas**. Conte. Se passou, corte: mais curto e mais enxuto sempre vence mais longo e enrolado. Mire no extremo inferior, a menos que a ideia realmente precise do espaço. Se o hook de uma ideia prometer explicitamente uma duração ("me dê sessenta segundos"), essa é a única exceção: cumpra a promessa em vez de cortar para a faixa padrão.

## Passo 2.4: Segurança, monetização e o CTA

- **Segurança (herdada da Fase 1):** nada de alegações médicas, curas ou "isto resolve X": mantenha a saúde no nível de estilo de vida/hábitos. Nada de retorno garantido ou aconselhamento financeiro específico: mantenha o dinheiro em princípios e mentalidade. Nada que leve a conta a ser sinalizada ou desmonetizada.
- **Não enfraqueça o produto dele:** se o personagem vende algo próprio, o roteiro nunca pode argumentar contra isso. Onde couber, conduza naturalmente até o produto.
- **CTA:** termine todo roteiro com UM CTA falado curto como última linha: se ele vende um produto, uma indicação suave que combine com o personagem (aponte para o que está na bio, sem venda agressiva); caso contrário, uma linha leve de seguir/engajar na voz do personagem. Mantenha em uma linha e marque-a para que o usuário possa apagá-la se preferir. Alguns hooks (um CTA forte de seguir colocado no topo, um clipe só de citação, uma piada que termina na punchline) não precisam de uma linha final enxertada: use o bom senso em vez de forçar uma em todo roteiro.

## Passo 2.5: Saída: um cartão filmável por vídeo

Para cada roteiro, entregue exatamente isto:

**[Título da ideia]**
- **Texto na tela (legenda do hook):** "…", a versão do hook para quem está sem som, curta o bastante para ler em um segundo.
- **Cenário:** [trazido da ideia, escrito para encaixar direto em um prompt de imagem/cena].
- **Roteiro:**
  > [roteiro falado limpo aqui, hook primeiro, linhas curtas, terminando com a linha de CTA se houver]
- **Duração:** ~N palavras (~S segundos)

Mantenha o bloco do roteiro limpo e pronto para copiar e colar, para jogar direto em uma ferramenta de voz sem nenhuma edição. Sem preâmbulo, sem explicação do seu processo, só o(s) cartão(ões).
