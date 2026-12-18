## TikTok

Planeja e escreve vídeos de TikTok que prendem a atenção e convidam à resposta.

### TT-01 Estratégia de TikTok

**Para que serve.** Define a função, os pilares e os formatos do TikTok.

**Quando usar.** A cada trimestre.

**O que colar.** O arquivo de Contexto da Marca. Resultados e pilares do TikTok.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill TT-01, TikTok Strategy.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill define a
função, os pilares e os formatos do TikTok.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça-o antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Registre cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Plano: Função, Formatos, Posts por semana, Métricas.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (TT-02) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: resultados e pilares do TikTok.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: defina a função, os pilares e os formatos do TikTok.
4. Preencha a saída: plano: Função, Formatos, Posts por semana, Métricas.
5. Execute as três verificações e passe o resultado para TT-02.

**Modelo de saída.** Plano: Função, Formatos, Posts por semana, Métricas. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os resultados e pilares do TikTok da Forkcast. Saída: plano: Função, Formatos, Posts por semana, Métricas, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e os resultados e pilares do TikTok.

**Passa para.** TT-02 Redator de Hooks para TikTok.

### TT-02 Redator de Hooks para TikTok

**Para que serve.** Escreve frases de abertura para vídeos do TikTok.

**Quando usar.** Antes de cada vídeo.

**O que colar.** O arquivo de Contexto da Marca. Tema e público.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill TT-02, TikTok Hook Writer.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill escreve
frases de abertura para vídeos do TikTok.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça-o antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Registre cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Hook, Tipo, Ideia do primeiro frame.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (TT-03) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: tema e público.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreva frases de abertura para vídeos do TikTok.
4. Preencha a saída: tabela: Hook, Tipo, Ideia do primeiro frame.
5. Execute as três verificações e passe o resultado para TT-03.

**Modelo de saída.** Tabela: Hook, Tipo, Ideia do primeiro frame. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o tema e o público da Forkcast. Saída: tabela: Hook, Tipo, Ideia do primeiro frame, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e o tema e o público.

**Passa para.** TT-03 Roteirista de TikTok.

### TT-03 Roteirista de TikTok

**Para que serve.** Escreve um roteiro curto de TikTok a partir de um hook.

**Quando usar.** Depois de escolher um hook.

**O que colar.** O arquivo de Contexto da Marca. Hook e mensagem principal.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill TT-03, TikTok Script Writer.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill escreve um
roteiro curto de TikTok a partir de um hook.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça-o antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Registre cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela de roteiro: Tempo, Visual, Fala, Texto na tela.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (TT-06, TT-07) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: hook e mensagem principal.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreva um roteiro curto de TikTok a partir de um hook.
4. Preencha a saída: tabela de roteiro: Tempo, Visual, Fala, Texto na tela.
5. Execute as três verificações e passe o resultado para TT-06, TT-07.

**Modelo de saída.** Tabela de roteiro: Tempo, Visual, Fala, Texto na tela. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o hook e a mensagem principal da Forkcast. Saída: tabela de roteiro: Tempo, Visual, Fala, Texto na tela, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e o hook e a mensagem principal.

**Passa para.** TT-06 Redator de Texto na Tela, TT-07 Redator de Legendas para TikTok.

### TT-04 Checagem de Fit com Trends

**Para que serve.** Decide se uma trend combina com a marca.

**Quando usar.** Quando uma trend parecer tentadora.

**O que colar.** O arquivo de Contexto da Marca. A trend em suas palavras e os limites (guardrails).

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill TT-04, Trend Fit Check.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill decide se
uma trend combina com a marca.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça-o antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Registre cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Veredito: Usar, Adaptar ou Descartar, com uma ideia adaptada.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (TT-03) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: a trend em suas palavras e os limites (guardrails).
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: decida se uma trend combina com a marca.
4. Preencha a saída: veredito: Usar, Adaptar ou Descartar, com uma ideia adaptada.
5. Execute as três verificações e passe o resultado para TT-03.

**Modelo de saída.** Veredito: Usar, Adaptar ou Descartar, com uma ideia adaptada. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais a trend em suas palavras e os limites (guardrails) da Forkcast. Saída: veredito: Usar, Adaptar ou Descartar, com uma ideia adaptada, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e a trend em suas palavras e os limites (guardrails).

**Passa para.** TT-03 Roteirista de TikTok.

### TT-05 Escolha de Som

**Para que serve.** Define regras para escolher sons e músicas.

**Quando usar.** Antes de postar um vídeo.

**O que colar.** O arquivo de Contexto da Marca. Ideia do vídeo e os sons que você tem autorização para usar.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill TT-05, Sound Picker.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill define
regras para escolher sons e músicas.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça-o antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Registre cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Tipo de som, Aderência, Checagem de licença, Escolha.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (TT-15) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: ideia do vídeo e os sons que você tem autorização para usar.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: defina regras para escolher sons e músicas.
4. Preencha a saída: tabela: Tipo de som, Aderência, Checagem de licença, Escolha.
5. Execute as três verificações e passe o resultado para TT-15.

**Modelo de saída.** Tabela: Tipo de som, Aderência, Checagem de licença, Escolha. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais a ideia do vídeo e os sons que a Forkcast tem autorização para usar. Saída: tabela: Tipo de som, Aderência, Checagem de licença, Escolha, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e a ideia do vídeo e os sons que você tem autorização para usar.

**Passa para.** TT-15 Revisão de Post no TikTok.

### TT-06 Redator de Texto na Tela

**Para que serve.** Escreve as palavras que aparecem na tela, linha a linha.

**Quando usar.** Depois que o roteiro estiver final.

**O que colar.** O arquivo de Contexto da Marca. O roteiro.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill TT-06, On-Screen Text Writer.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill escreve as
palavras que aparecem na tela, linha a linha.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça-o antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Registre cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Tempo, Texto, Posição.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (TT-15) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: o roteiro.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreva as palavras que aparecem na tela, linha a linha.
4. Preencha a saída: tabela: Tempo, Texto, Posição.
5. Execute as três verificações e passe o resultado para TT-15.

**Modelo de saída.** Tabela: Tempo, Texto, Posição. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o roteiro da Forkcast. Saída: tabela: Tempo, Texto, Posição, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e o roteiro.

**Passa para.** TT-15 Revisão de Post no TikTok.

### TT-07 Redator de Legendas para TikTok

**Para que serve.** Escreve legendas para o TikTok.

**Quando usar.** Antes de postar.

**O que colar.** O arquivo de Contexto da Marca. Vídeo e objetivo.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill TT-07, TikTok Caption Writer.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill escreve
legendas para o TikTok.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça-o antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Registre cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Três opções de legenda.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (TT-13) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: vídeo e objetivo.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreva legendas para o TikTok.
4. Preencha a saída: três opções de legenda.
5. Execute as três verificações e passe o resultado para TT-13.

**Modelo de saída.** Três opções de legenda. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o vídeo e o objetivo da Forkcast. Saída: três opções de legenda, preenchidas para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e o vídeo e o objetivo.

**Passa para.** TT-13 Palavras-chave de Busca no TikTok.

### TT-08 Ideias de Stitch e Dueto

**Para que serve.** Encontra ideias de vídeos-resposta usando stitch e duet.

**Quando usar.** Toda semana.

**O que colar.** O arquivo de Contexto da Marca. Vídeos do seu nicho que você viu.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill TT-08, Stitch and Duet Ideas.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill encontra
ideias de vídeos-resposta usando stitch e duet.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça-o antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Registre cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Ideia de origem, Ângulo da resposta, Hook.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (TT-03) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: vídeos do seu nicho que você viu.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: encontre ideias de vídeos-resposta usando stitch e duet.
4. Preencha a saída: tabela: Ideia de origem, Ângulo da resposta, Hook.
5. Execute as três verificações e passe o resultado para TT-03.

**Modelo de saída.** Tabela: Ideia de origem, Ângulo da resposta, Hook. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os vídeos do nicho da Forkcast que você viu. Saída: tabela: Ideia de origem, Ângulo da resposta, Hook, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e os vídeos do seu nicho que você viu.

**Passa para.** TT-03 Roteirista de TikTok.

### TT-09 Planejador de Séries no TikTok

**Para que serve.** Planeja uma série recorrente no TikTok.

**Quando usar.** Quando um vídeo funcionar.

**O que colar.** O arquivo de Contexto da Marca. O vídeo vencedor.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill TT-09, TikTok Series Planner.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill planeja
uma série recorrente no TikTok.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça-o antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Registre cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Nome da série, promessa, 10 títulos de episódio, cadência.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (TT-03) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: o vídeo vencedor.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeje uma série recorrente no TikTok.
4. Preencha a saída: nome da série, promessa, 10 títulos de episódio, cadência.
5. Execute as três verificações e passe o resultado para TT-03.

**Modelo de saída.** Nome da série, promessa, 10 títulos de episódio, cadência. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o vídeo vencedor da Forkcast. Saída: nome da série, promessa, 10 títulos de episódio, cadência, preenchidos para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e o vídeo vencedor.

**Passa para.** TT-03 Roteirista de TikTok.

### TT-10 Plano de Live no TikTok

**Para que serve.** Planeja uma live no TikTok.

**Quando usar.** Todo mês ou em lançamentos.

**O que colar.** O arquivo de Contexto da Marca. Tema e apresentador.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill TT-10, TikTok Live Plan.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill planeja
uma live no TikTok.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça-o antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Registre cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Roteiro de produção: Horários, Blocos, Perguntas.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (CM-13) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: tema e apresentador.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeje uma live no TikTok.
4. Preencha a saída: roteiro de produção: Horários, Blocos, Perguntas.
5. Execute as três verificações e passe o resultado para CM-13.

**Modelo de saída.** Roteiro de produção: Horários, Blocos, Perguntas. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o tema e o apresentador da Forkcast. Saída: roteiro de produção: Horários, Blocos, Perguntas, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e o tema e o apresentador.

**Passa para.** CM-13 Plano de Resposta dos Creators.

### TT-11 Carrosséis no Modo Foto

**Para que serve.** Escreve carrosséis de fotos para o TikTok.

**Quando usar.** Para temas de passo a passo e listas.

**O que colar.** O arquivo de Contexto da Marca. Tema e pontos.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill TT-11, Photo Mode Carousels.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill escreve
carrosséis de fotos para o TikTok.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça-o antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Registre cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Slide, Texto.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (TT-07) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: tema e pontos.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreva carrosséis de fotos para o TikTok.
4. Preencha a saída: tabela: Slide, Texto.
5. Execute as três verificações e passe o resultado para TT-07.

**Modelo de saída.** Tabela: Slide, Texto. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o tema e os pontos da Forkcast. Saída: tabela: Slide, Texto, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e o tema e os pontos.

**Passa para.** TT-07 Redator de Legendas para TikTok.

### TT-12 Vídeos-Resposta a Comentários

**Para que serve.** Transforma comentários em vídeos-resposta.

**Quando usar.** Toda semana.

**O que colar.** O arquivo de Contexto da Marca. Principais comentários.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill TT-12, Comment Reply Videos.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill
transforma comentários em vídeos-resposta.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça-o antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Registre cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Comentário, Ideia de vídeo, Hook.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (TT-03) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: principais comentários.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: transforme comentários em vídeos-resposta.
4. Preencha a saída: tabela: Comentário, Ideia de vídeo, Hook.
5. Execute as três verificações e passe o resultado para TT-03.

**Modelo de saída.** Tabela: Comentário, Ideia de vídeo, Hook. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os principais comentários da Forkcast. Saída: tabela: Comentário, Ideia de vídeo, Hook, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e os principais comentários.

**Passa para.** TT-03 Roteirista de TikTok.

### TT-13 Palavras-chave de Busca no TikTok

**Para que serve.** Monta conjuntos de palavras-chave para a busca do TikTok.

**Quando usar.** Todo mês.

**O que colar.** O arquivo de Contexto da Marca. Pilares e perguntas.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill TT-13, TikTok Search
Keywords.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill monta
conjuntos de palavras-chave para a busca do TikTok.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça-o antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Registre cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Pilar, Palavras-chave, Onde usar.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (TT-07) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: pilares e perguntas.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: monte conjuntos de palavras-chave para a busca do TikTok.
4. Preencha a saída: tabela: Pilar, Palavras-chave, Onde usar.
5. Execute as três verificações e passe o resultado para TT-07.

**Modelo de saída.** Tabela: Pilar, Palavras-chave, Onde usar. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os pilares e as perguntas da Forkcast. Saída: tabela: Pilar, Palavras-chave, Onde usar, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e os pilares e as perguntas.

**Passa para.** TT-07 Redator de Legendas para TikTok.

### TT-14 Auditoria de Perfil no TikTok

**Para que serve.** Revisa o perfil do TikTok.

**Quando usar.** Todo trimestre.

**O que colar.** O arquivo de Contexto da Marca. Dados do perfil.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill TT-14, TikTok Profile Audit.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill revisa o
perfil do TikTok.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça-o antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Registre cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Item, Atual, Reescrita, Por quê.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (TT-01) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: dados do perfil.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: revise o perfil do TikTok.
4. Preencha a saída: tabela: Item, Atual, Reescrita, Por quê.
5. Execute as três verificações e passe o resultado para TT-01.

**Modelo de saída.** Tabela: Item, Atual, Reescrita, Por quê. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os dados do perfil da Forkcast. Saída: tabela: Item, Atual, Reescrita, Por quê, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e os dados do perfil.

**Passa para.** TT-01 Estratégia de TikTok.

### TT-15 Revisão de Post no TikTok

**Para que serve.** Revisa um TikTok antes de ir ao ar.

**Quando usar.** Antes de cada post.

**O que colar.** O arquivo de Contexto da Marca. Roteiro e descrição da edição.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill TT-15, TikTok Post Review.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill revisa um
TikTok antes de ir ao ar.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça-o antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Registre cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Veredito com ajustes: Hook, Ritmo, Texto, Som, Chamada para ação.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (AR-02) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: roteiro e descrição da edição.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: revise um TikTok antes de ir ao ar.
4. Preencha a saída: veredito com ajustes: Hook, Ritmo, Texto, Som, Chamada para ação.
5. Execute as três verificações e passe o resultado para AR-02.

**Modelo de saída.** Veredito com ajustes: Hook, Ritmo, Texto, Som, Chamada para ação. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o roteiro e a descrição da edição da Forkcast. Saída: veredito com ajustes: Hook, Ritmo, Texto, Som, Chamada para ação, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e o roteiro e a descrição da edição.

**Passa para.** AR-02 Revisão de Desempenho de Post.

Quer creators gravando e postando por você em escala, junto com seus anúncios pagos? A UGC Ninja faz distribuição orgânica de UGC para apps, games e marcas de consumo. Agende uma conversa pela página do recurso.

