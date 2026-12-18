## Vídeo curto

Cria vídeos curtos que seguram os primeiros segundos e são assistidos até o fim.

### SV-01 Banco de Hooks

**Para que serve.** Escreve 20 frases de abertura para um pilar ou tema.

**Quando usar.** Antes de roteirizar qualquer vídeo curto.

**O que colar.** O arquivo de Contexto da Marca. O pilar ou tema e o espectador-alvo.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill SV-01, Banco de Hooks.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill escreve 20
frases de abertura para um pilar ou tema.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se
faltar um fato de que você precisa, peça antes de começar. Se eu
ainda não tenho dados, entregue uma versão que funcione sem eles e
diga o que passar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme
que publicou, respondeu ou viu qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Hook, Tipo, Ideia do primeiro frame, Pilar.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre SV-02 e SV-03 rodar em
   seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: o pilar ou tema e o espectador-alvo.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve 20 frases de abertura para um pilar ou tema.
4. Preencha a saída: tabela: Hook, Tipo, Ideia do primeiro frame, Pilar.
5. Faça as três verificações e passe o resultado para SV-02, SV-03.

**Modelo de saída.** Tabela: Hook, Tipo, Ideia do primeiro frame, Pilar. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o pilar ou tema e o espectador-alvo da Forkcast. Saída: tabela: Hook, Tipo, Ideia do primeiro frame, Pilar, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e o pilar ou tema e o espectador-alvo.

**Passa para.** SV-02 Briefing do Primeiro Frame, SV-03 Roteirista de Vídeo Curto.

### SV-02 Briefing do Primeiro Frame

**Para que serve.** Descreve o que o espectador vê no primeiro segundo.

**Quando usar.** Quando as visualizações caem nos primeiros segundos.

**O que colar.** O arquivo de Contexto da Marca. O hook e o produto.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill SV-02, Briefing do Primeiro Frame.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill descreve o
que o espectador vê no primeiro segundo.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se
faltar um fato de que você precisa, peça antes de começar. Se eu
ainda não tenho dados, entregue uma versão que funcione sem eles e
diga o que passar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme
que publicou, respondeu ou viu qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Briefing: Plano, Movimento, Texto na tela, Som, Por que faz a
   pessoa parar de rolar o feed.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre SV-04 e SV-06 rodar em
   seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: o hook e o produto.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: descreve o que o espectador vê no primeiro segundo.
4. Preencha a saída: briefing: Plano, Movimento, Texto na tela, Som, Por que faz a pessoa parar de rolar o feed.
5. Faça as três verificações e passe o resultado para SV-04, SV-06.

**Modelo de saída.** Briefing: Plano, Movimento, Texto na tela, Som, Por que faz a pessoa parar de rolar o feed. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o hook e o produto da Forkcast. Saída: briefing: Plano, Movimento, Texto na tela, Som, Por que faz a pessoa parar de rolar o feed, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e o hook e o produto.

**Passa para.** SV-04 Lista de Planos, SV-06 Texto na Tela.

### SV-03 Roteirista de Vídeo Curto

**Para que serve.** Escreve um roteiro de 20 a 45 segundos a partir de um hook.

**Quando usar.** Depois que um hook é escolhido.

**O que colar.** O arquivo de Contexto da Marca. O hook escolhido e a mensagem principal.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill SV-03, Roteirista de Vídeo Curto.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill escreve um
roteiro de 20 a 45 segundos a partir de um hook.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se
faltar um fato de que você precisa, peça antes de começar. Se eu
ainda não tenho dados, entregue uma versão que funcione sem eles e
diga o que passar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme
que publicou, respondeu ou viu qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela do roteiro: Tempo, Imagem, Fala, Texto na tela.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre SV-04, SV-06 e CU-06
   rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: o hook escolhido e a mensagem principal.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve um roteiro de 20 a 45 segundos a partir de um hook.
4. Preencha a saída: tabela do roteiro: Tempo, Imagem, Fala, Texto na tela.
5. Faça as três verificações e passe o resultado para SV-04, SV-06, CU-06.

**Modelo de saída.** Tabela do roteiro: Tempo, Imagem, Fala, Texto na tela. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o hook escolhido e a mensagem principal da Forkcast. Saída: tabela do roteiro: Tempo, Imagem, Fala, Texto na tela, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e o hook escolhido e a mensagem principal.

**Passa para.** SV-04 Lista de Planos, SV-06 Texto na Tela, CU-06 Roteirista de UGC.

### SV-04 Lista de Planos

**Para que serve.** Transforma um roteiro em uma lista de planos para filmar.

**Quando usar.** Antes de filmar.

**O que colar.** O arquivo de Contexto da Marca. O roteiro.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill SV-04, Lista de Planos.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill transforma
um roteiro em uma lista de planos para filmar.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se
faltar um fato de que você precisa, peça antes de começar. Se eu
ainda não tenho dados, entregue uma versão que funcione sem eles e
diga o que passar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme
que publicou, respondeu ou viu qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Plano, Enquadramento, Ação, Objetos de cena, Locação.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre SV-05 e SV-07 rodar em
   seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: o roteiro.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: transforma um roteiro em uma lista de planos para filmar.
4. Preencha a saída: tabela: Plano, Enquadramento, Ação, Objetos de cena, Locação.
5. Faça as três verificações e passe o resultado para SV-05, SV-07.

**Modelo de saída.** Tabela: Plano, Enquadramento, Ação, Objetos de cena, Locação. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o roteiro da Forkcast. Saída: tabela: Plano, Enquadramento, Ação, Objetos de cena, Locação, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e o roteiro.

**Passa para.** SV-05 Lista de B-Roll, SV-07 Notas de Edição.

### SV-05 Lista de B-Roll

**Para que serve.** Lista os planos de apoio (cutaways) que reforçam o roteiro.

**Quando usar.** Antes de filmar ou quando a edição fica sem imagens.

**O que colar.** O arquivo de Contexto da Marca. O roteiro.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill SV-05, Lista de B-Roll.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill lista os
planos de apoio que reforçam o roteiro.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se
faltar um fato de que você precisa, peça antes de começar. Se eu
ainda não tenho dados, entregue uma versão que funcione sem eles e
diga o que passar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme
que publicou, respondeu ou viu qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Trecho que cobre, Plano de B-roll, Duração.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre SV-07 rodar em seguida,
   e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: o roteiro.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: lista os planos de apoio que reforçam o roteiro.
4. Preencha a saída: tabela: Trecho que cobre, Plano de B-roll, Duração.
5. Faça as três verificações e passe o resultado para SV-07.

**Modelo de saída.** Tabela: Trecho que cobre, Plano de B-roll, Duração. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o roteiro da Forkcast. Saída: tabela: Trecho que cobre, Plano de B-roll, Duração, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e o roteiro.

**Passa para.** SV-07 Notas de Edição.

### SV-06 Texto na Tela

**Para que serve.** Escreve, linha por linha, as palavras que aparecem na tela.

**Quando usar.** Depois que o roteiro está final.

**O que colar.** O arquivo de Contexto da Marca. O roteiro.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill SV-06, Texto na Tela.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill escreve,
linha por linha, as palavras que aparecem na tela.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se
faltar um fato de que você precisa, peça antes de começar. Se eu
ainda não tenho dados, entregue uma versão que funcione sem eles e
diga o que passar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme
que publicou, respondeu ou viu qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Tempo, Texto, Posição.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre SV-07 rodar em seguida,
   e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: o roteiro.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve, linha por linha, as palavras que aparecem na tela.
4. Preencha a saída: tabela: Tempo, Texto, Posição.
5. Faça as três verificações e passe o resultado para SV-07.

**Modelo de saída.** Tabela: Tempo, Texto, Posição. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o roteiro da Forkcast. Saída: tabela: Tempo, Texto, Posição, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e o roteiro.

**Passa para.** SV-07 Notas de Edição.

### SV-07 Notas de Edição

**Para que serve.** Escreve notas que um editor consegue seguir sem precisar de uma ligação.

**Quando usar.** Antes de entregar o material bruto a um editor.

**O que colar.** O arquivo de Contexto da Marca. Roteiro, lista de planos, anotações das imagens gravadas.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill SV-07, Notas de Edição.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill escreve
notas que um editor consegue seguir sem precisar de uma ligação.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se
faltar um fato de que você precisa, peça antes de começar. Se eu
ainda não tenho dados, entregue uma versão que funcione sem eles e
diga o que passar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme
que publicou, respondeu ou viu qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Notas: Ordem dos cortes, Ritmo, Texto, Som, Duração, Tamanhos de
   exportação.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre SV-15 rodar em seguida,
   e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: roteiro, lista de planos, anotações das imagens gravadas.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve notas que um editor consegue seguir sem precisar de uma ligação.
4. Preencha a saída: notas: Ordem dos cortes, Ritmo, Texto, Som, Duração, Tamanhos de exportação.
5. Faça as três verificações e passe o resultado para SV-15.

**Modelo de saída.** Notas: Ordem dos cortes, Ritmo, Texto, Som, Duração, Tamanhos de exportação. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais roteiro, lista de planos e anotações das imagens gravadas da Forkcast. Saída: notas: Ordem dos cortes, Ritmo, Texto, Som, Duração, Tamanhos de exportação, preenchidas para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e roteiro, lista de planos, anotações das imagens gravadas.

**Passa para.** SV-15 Revisão de Vídeo.

### SV-08 Redator de Legendas de Vídeo

**Para que serve.** Escreve a legenda que vai embaixo do vídeo.

**Quando usar.** Antes de publicar.

**O que colar.** O arquivo de Contexto da Marca. O roteiro final e a plataforma.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill SV-08, Redator de Legendas de
Vídeo.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill escreve a
legenda que vai embaixo do vídeo.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se
faltar um fato de que você precisa, peça antes de começar. Se eu
ainda não tenho dados, entregue uma versão que funcione sem eles e
diga o que passar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme
que publicou, respondeu ou viu qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Três opções de legenda, cada uma com uma chamada para ação (CTA).
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre DR-06 rodar em seguida,
   e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: o roteiro final e a plataforma.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve a legenda que vai embaixo do vídeo.
4. Preencha a saída: três opções de legenda, cada uma com uma chamada para ação (CTA).
5. Faça as três verificações e passe o resultado para DR-06.

**Modelo de saída.** Três opções de legenda, cada uma com uma chamada para ação (CTA). Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o roteiro final e a plataforma da Forkcast. Saída: três opções de legenda, cada uma com uma chamada para ação (CTA), preenchidas para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e o roteiro final e a plataforma.

**Passa para.** DR-06 Adaptador de Legendas.

### SV-09 Checagem de Aderência a Tendências

**Para que serve.** Decide se uma tendência combina com a marca e como usá-la.

**Quando usar.** Quando uma tendência parece tentadora.

**O que colar.** O arquivo de Contexto da Marca. A tendência em suas palavras e os limites da marca.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill SV-09, Checagem de Aderência a
Tendências.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill decide se
uma tendência combina com a marca e como usá-la.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se
faltar um fato de que você precisa, peça antes de começar. Se eu
ainda não tenho dados, entregue uma versão que funcione sem eles e
diga o que passar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme
que publicou, respondeu ou viu qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Veredito: Usar, Adaptar ou Descartar, com uma ideia adaptada.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre SV-03 e BV-09 rodar em
   seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: a tendência em suas palavras e os limites da marca.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: decide se uma tendência combina com a marca e como usá-la.
4. Preencha a saída: veredito: Usar, Adaptar ou Descartar, com uma ideia adaptada.
5. Faça as três verificações e passe o resultado para SV-03, BV-09.

**Modelo de saída.** Veredito: Usar, Adaptar ou Descartar, com uma ideia adaptada. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais a tendência em suas palavras e os limites da marca da Forkcast. Saída: veredito: Usar, Adaptar ou Descartar, com uma ideia adaptada, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e a tendência em suas palavras e os limites da marca.

**Passa para.** SV-03 Roteirista de Vídeo Curto, BV-09 Limites da Marca.

### SV-10 Biblioteca de Formatos

**Para que serve.** Mantém uma lista de formatos de vídeo repetíveis, com regras para cada um.

**Quando usar.** Todo mês.

**O que colar.** O arquivo de Contexto da Marca. Vídeos anteriores e resultados.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill SV-10, Biblioteca de Formatos.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill mantém uma
lista de formatos de vídeo repetíveis, com regras para cada um.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se
faltar um fato de que você precisa, peça antes de começar. Se eu
ainda não tenho dados, entregue uma versão que funcione sem eles e
diga o que passar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme
que publicou, respondeu ou viu qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Formato, Estrutura, Duração, Melhor pilar, Resultados até
   agora.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre SV-03 e AT-04 rodar em
   seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: vídeos anteriores e resultados.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: mantém uma lista de formatos de vídeo repetíveis, com regras para cada um.
4. Preencha a saída: tabela: Formato, Estrutura, Duração, Melhor pilar, Resultados até agora.
5. Faça as três verificações e passe o resultado para SV-03, AT-04.

**Modelo de saída.** Tabela: Formato, Estrutura, Duração, Melhor pilar, Resultados até agora. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais vídeos anteriores e resultados da Forkcast. Saída: tabela: Formato, Estrutura, Duração, Melhor pilar, Resultados até agora, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e vídeos anteriores e resultados.

**Passa para.** SV-03 Roteirista de Vídeo Curto, AT-04 Localizador de Formatos Vencedores.

### SV-11 Plano de TikTok

**Para que serve.** Planeja um mês de posts no TikTok por pilar e formato.

**Quando usar.** Todo mês.

**O que colar.** O arquivo de Contexto da Marca. Pilares e resultados no TikTok.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill SV-11, Plano de TikTok.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill planeja um
mês de posts no TikTok por pilar e formato.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se
faltar um fato de que você precisa, peça antes de começar. Se eu
ainda não tenho dados, entregue uma versão que funcione sem eles e
diga o que passar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme
que publicou, respondeu ou viu qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Data, Pilar, Formato, Hook, Status.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre SV-03 rodar em seguida,
   e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: pilares e resultados no TikTok.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeja um mês de posts no TikTok por pilar e formato.
4. Preencha a saída: tabela: Data, Pilar, Formato, Hook, Status.
5. Faça as três verificações e passe o resultado para SV-03.

**Modelo de saída.** Tabela: Data, Pilar, Formato, Hook, Status. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais pilares e resultados no TikTok da Forkcast. Saída: tabela: Data, Pilar, Formato, Hook, Status, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e pilares e resultados no TikTok.

**Passa para.** SV-03 Roteirista de Vídeo Curto.

### SV-12 Plano de Reels

**Para que serve.** Planeja um mês de Reels no Instagram por pilar e formato.

**Quando usar.** Todo mês.

**O que colar.** O arquivo de Contexto da Marca. Pilares e resultados dos Reels.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill SV-12, Plano de Reels.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill planeja um
mês de Reels no Instagram por pilar e formato.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se
faltar um fato de que você precisa, peça antes de começar. Se eu
ainda não tenho dados, entregue uma versão que funcione sem eles e
diga o que passar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme
que publicou, respondeu ou viu qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Data, Pilar, Formato, Hook, Status.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre SV-03 rodar em seguida,
   e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: pilares e resultados dos Reels.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeja um mês de Reels no Instagram por pilar e formato.
4. Preencha a saída: tabela: Data, Pilar, Formato, Hook, Status.
5. Faça as três verificações e passe o resultado para SV-03.

**Modelo de saída.** Tabela: Data, Pilar, Formato, Hook, Status. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais pilares e resultados dos Reels da Forkcast. Saída: tabela: Data, Pilar, Formato, Hook, Status, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e pilares e resultados dos Reels.

**Passa para.** SV-03 Roteirista de Vídeo Curto.

### SV-13 Plano de Shorts

**Para que serve.** Planeja um mês de YouTube Shorts por pilar e formato.

**Quando usar.** Todo mês.

**O que colar.** O arquivo de Contexto da Marca. Pilares e resultados dos Shorts.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill SV-13, Plano de Shorts.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill planeja um
mês de YouTube Shorts por pilar e formato.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se
faltar um fato de que você precisa, peça antes de começar. Se eu
ainda não tenho dados, entregue uma versão que funcione sem eles e
diga o que passar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme
que publicou, respondeu ou viu qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Data, Pilar, Formato, Hook, Status.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre SV-03 rodar em seguida,
   e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: pilares e resultados dos Shorts.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeja um mês de YouTube Shorts por pilar e formato.
4. Preencha a saída: tabela: Data, Pilar, Formato, Hook, Status.
5. Faça as três verificações e passe o resultado para SV-03.

**Modelo de saída.** Tabela: Data, Pilar, Formato, Hook, Status. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais pilares e resultados dos Shorts da Forkcast. Saída: tabela: Data, Pilar, Formato, Hook, Status, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e pilares e resultados dos Shorts.

**Passa para.** SV-03 Roteirista de Vídeo Curto.

### SV-14 Ideias de Loop

**Para que serve.** Cria finais que levam de volta ao começo do vídeo.

**Quando usar.** Quando o tempo assistido cai antes do fim.

**O que colar.** O arquivo de Contexto da Marca. Um roteiro ou o esboço do vídeo.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill SV-14, Ideias de Loop.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill cria
finais que levam de volta ao começo do vídeo.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se
faltar um fato de que você precisa, peça antes de começar. Se eu
ainda não tenho dados, entregue uma versão que funcione sem eles e
diga o que passar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme
que publicou, respondeu ou viu qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Três finais em loop, cada um com a primeira frase correspondente.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre SV-03 e AT-03 rodar em
   seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: um roteiro ou o esboço do vídeo.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: cria finais que levam de volta ao começo do vídeo.
4. Preencha a saída: três finais em loop, cada um com a primeira frase correspondente.
5. Faça as três verificações e passe o resultado para SV-03, AT-03.

**Modelo de saída.** Três finais em loop, cada um com a primeira frase correspondente. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais um roteiro ou o esboço do vídeo da Forkcast. Saída: três finais em loop, cada um com a primeira frase correspondente, preenchidos para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e um roteiro ou o esboço do vídeo.

**Passa para.** SV-03 Roteirista de Vídeo Curto, AT-03 Notas do Gráfico de Retenção.

### SV-15 Revisão de Vídeo

**Para que serve.** Revisa um rascunho de vídeo antes de ele ir ao ar.

**Quando usar.** Antes de todo post.

**O que colar.** O arquivo de Contexto da Marca. Roteiro, texto na tela e uma descrição da edição.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill SV-15, Revisão de Vídeo.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill revisa um
rascunho de vídeo antes de ele ir ao ar.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se
faltar um fato de que você precisa, peça antes de começar. Se eu
ainda não tenho dados, entregue uma versão que funcione sem eles e
diga o que passar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme
que publicou, respondeu ou viu qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Veredito em checklist: Hook, Ritmo, Clareza, Chamada para ação,
   Correções.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre AT-02 rodar em seguida,
   e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: roteiro, texto na tela e uma descrição da edição.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: revisa um rascunho de vídeo antes de ele ir ao ar.
4. Preencha a saída: veredito em checklist: Hook, Ritmo, Clareza, Chamada para ação, Correções.
5. Faça as três verificações e passe o resultado para AT-02.

**Modelo de saída.** Veredito em checklist: Hook, Ritmo, Clareza, Chamada para ação, Correções. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais roteiro, texto na tela e uma descrição da edição da Forkcast. Saída: veredito em checklist: Hook, Ritmo, Clareza, Chamada para ação, Correções, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e roteiro, texto na tela e uma descrição da edição.

**Passa para.** AT-02 Análise de Desempenho de Post.

Quer creators gravando e publicando por você em escala, junto com seus anúncios pagos? A UGC Ninja faz a distribuição orgânica de UGC para apps, games e marcas de consumo. Agende uma conversa pela página de recursos.

