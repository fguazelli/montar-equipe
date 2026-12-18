## LinkedIn

Escreve posts de fundador e de empresa que geram confiança com um público profissional.

### LI-01 Estratégia de LinkedIn

**Para que serve.** Define a função, os pilares e os formatos do LinkedIn.

**Quando usar.** A cada trimestre.

**O que colar.** O arquivo de Contexto da Marca. Resultados e metas do LinkedIn.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill LI-01, LinkedIn Strategy.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill define a
função, os pilares e os formatos do LinkedIn.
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
4. Uma linha com o título Próximo: qual skill rodar em seguida (LI-14) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: resultados e metas do LinkedIn.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: defina a função, os pilares e os formatos do LinkedIn.
4. Preencha a saída: plano: Função, Formatos, Posts por semana, Métricas.
5. Execute as três verificações e passe o resultado para LI-14.

**Modelo de saída.** Plano: Função, Formatos, Posts por semana, Métricas. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os resultados e metas do LinkedIn da Forkcast. Saída: plano: Função, Formatos, Posts por semana, Métricas, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e os resultados e metas do LinkedIn.

**Passa para.** LI-14 Plano Semanal de LinkedIn.

### LI-02 Redator de Posts do Fundador

**Para que serve.** Escreve posts na voz do fundador.

**Quando usar.** Toda semana.

**O que colar.** O arquivo de Contexto da Marca. Anotações do fundador e amostras de voz.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill LI-02, Founder Post Writer.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill escreve
posts na voz do fundador.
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
1. Três posts com hook e fechamento.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (LI-15) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: anotações do fundador e amostras de voz.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreva posts na voz do fundador.
4. Preencha a saída: três posts com hook e fechamento.
5. Execute as três verificações e passe o resultado para LI-15.

**Modelo de saída.** Três posts com hook e fechamento. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais as anotações do fundador e as amostras de voz da Forkcast. Saída: três posts com hook e fechamento, preenchidos para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e as anotações do fundador e as amostras de voz.

**Passa para.** LI-15 Revisão de Post no LinkedIn.

### LI-03 Plano da Página da Empresa

**Para que serve.** Planeja posts para a página da empresa.

**Quando usar.** Todo mês.

**O que colar.** O arquivo de Contexto da Marca. Novidades, atualizações de produto, histórias do time.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill LI-03, Company Page Plan.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill planeja
posts para a página da empresa.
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
1. Tabela: Data, Post, Formato.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (LI-15) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: novidades, atualizações de produto, histórias do time.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeje posts para a página da empresa.
4. Preencha a saída: tabela: Data, Post, Formato.
5. Execute as três verificações e passe o resultado para LI-15.

**Modelo de saída.** Tabela: Data, Post, Formato. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais as novidades, atualizações de produto e histórias do time da Forkcast. Saída: tabela: Data, Post, Formato, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e as novidades, atualizações de produto, histórias do time.

**Passa para.** LI-15 Revisão de Post no LinkedIn.

### LI-04 Redator de Hooks para LinkedIn

**Para que serve.** Escreve primeiras linhas para posts do LinkedIn.

**Quando usar.** Antes de cada post.

**O que colar.** O arquivo de Contexto da Marca. Tema.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill LI-04, LinkedIn Hook Writer.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill escreve
primeiras linhas para posts do LinkedIn.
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
1. Dez linhas de hook.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (LI-02) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: tema.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreva primeiras linhas para posts do LinkedIn.
4. Preencha a saída: dez linhas de hook.
5. Execute as três verificações e passe o resultado para LI-02.

**Modelo de saída.** Dez linhas de hook. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o tema da Forkcast. Saída: dez linhas de hook, preenchidas para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e o tema.

**Passa para.** LI-02 Redator de Posts do Fundador.

### LI-05 Redator de Posts de História

**Para que serve.** Escreve um post de história a partir de um momento real.

**Quando usar.** Toda semana.

**O que colar.** O arquivo de Contexto da Marca. O momento e a lição.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill LI-05, Story Post Writer.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill escreve um
post de história a partir de um momento real.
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
1. Post: Hook, História, Lição, Fechamento.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (LI-15) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: o momento e a lição.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreva um post de história a partir de um momento real.
4. Preencha a saída: post: Hook, História, Lição, Fechamento.
5. Execute as três verificações e passe o resultado para LI-15.

**Modelo de saída.** Post: Hook, História, Lição, Fechamento. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o momento e a lição da Forkcast. Saída: post: Hook, História, Lição, Fechamento, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e o momento e a lição.

**Passa para.** LI-15 Revisão de Post no LinkedIn.

### LI-06 Redator de Carrossel em Documento

**Para que serve.** Escreve os slides de um post em formato de documento.

**Quando usar.** Para temas de passo a passo.

**O que colar.** O arquivo de Contexto da Marca. Tema e pontos.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill LI-06, Document Carousel
Writer.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill escreve os
slides de um post em formato de documento.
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
1. Tabela: Slide, Título, Linha de apoio.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (IG-06) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: tema e pontos.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreva os slides de um post em formato de documento.
4. Preencha a saída: tabela: Slide, Título, Linha de apoio.
5. Execute as três verificações e passe o resultado para IG-06.

**Modelo de saída.** Tabela: Slide, Título, Linha de apoio. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o tema e os pontos da Forkcast. Saída: tabela: Slide, Título, Linha de apoio, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e o tema e os pontos.

**Passa para.** IG-06 Briefing de Design de Carrossel.

### LI-07 Ideias de Enquete no LinkedIn

**Para que serve.** Escreve enquetes para o LinkedIn.

**Quando usar.** Todo mês.

**O que colar.** O arquivo de Contexto da Marca. Pilares.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill LI-07, LinkedIn Poll Ideas.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill escreve
enquetes para o LinkedIn.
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
1. Cinco enquetes com alternativas e uma ideia de acompanhamento.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (LI-14) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: pilares.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreva enquetes para o LinkedIn.
4. Preencha a saída: cinco enquetes com alternativas e uma ideia de acompanhamento.
5. Execute as três verificações e passe o resultado para LI-14.

**Modelo de saída.** Cinco enquetes com alternativas e uma ideia de acompanhamento. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os pilares da Forkcast. Saída: cinco enquetes com alternativas e uma ideia de acompanhamento, preenchidas para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e os pilares.

**Passa para.** LI-14 Plano Semanal de LinkedIn.

### LI-08 Plano de Comentários

**Para que serve.** Planeja comentários diários em posts relevantes.

**Quando usar.** Todo dia.

**O que colar.** O arquivo de Contexto da Marca. Contas e temas que você acompanha.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill LI-08, Commenting Plan.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill planeja
comentários diários em posts relevantes.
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
1. Tabela: Tipo de conta, Ângulo do comentário, Horário.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (CM-14) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: contas e temas que você acompanha.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeje comentários diários em posts relevantes.
4. Preencha a saída: tabela: Tipo de conta, Ângulo do comentário, Horário.
5. Execute as três verificações e passe o resultado para CM-14.

**Modelo de saída.** Tabela: Tipo de conta, Ângulo do comentário, Horário. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais as contas e os temas que a Forkcast acompanha. Saída: tabela: Tipo de conta, Ângulo do comentário, Horário, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e as contas e os temas que você acompanha.

**Passa para.** CM-14 Rotina Diária de Engajamento.

### LI-09 Kit de Embaixadores (Funcionários)

**Para que serve.** Entrega ao time posts para compartilhar com as próprias palavras.

**Quando usar.** Em lançamentos e posts importantes.

**O que colar.** O arquivo de Contexto da Marca. A novidade e as funções do time.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill LI-09, Employee Advocacy Kit.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill entrega ao
time posts para compartilhar com as próprias palavras.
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
1. Kit: Três rascunhos, Regras, Links.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (LI-14) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: a novidade e as funções do time.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: entregue ao time posts para compartilhar com as próprias palavras.
4. Preencha a saída: kit: Três rascunhos, Regras, Links.
5. Execute as três verificações e passe o resultado para LI-14.

**Modelo de saída.** Kit: Três rascunhos, Regras, Links. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais a novidade e as funções do time da Forkcast. Saída: kit: Três rascunhos, Regras, Links, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e a novidade e as funções do time.

**Passa para.** LI-14 Plano Semanal de LinkedIn.

### LI-10 Plano de Newsletter no LinkedIn

**Para que serve.** Planeja uma newsletter no LinkedIn.

**Quando usar.** Todo mês.

**O que colar.** O arquivo de Contexto da Marca. Pilares e público.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill LI-10, LinkedIn Newsletter
Plan.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill planeja
uma newsletter no LinkedIn.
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
1. Plano: Nome, Promessa, Títulos de cinco edições, Periodicidade.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (LI-14) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: pilares e público.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeje uma newsletter no LinkedIn.
4. Preencha a saída: plano: Nome, Promessa, Títulos de cinco edições, Periodicidade.
5. Execute as três verificações e passe o resultado para LI-14.

**Modelo de saída.** Plano: Nome, Promessa, Títulos de cinco edições, Periodicidade. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os pilares e o público da Forkcast. Saída: plano: Nome, Promessa, Títulos de cinco edições, Periodicidade, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e os pilares e o público.

**Passa para.** LI-14 Plano Semanal de LinkedIn.

### LI-11 Plano de Divulgação de Eventos

**Para que serve.** Planeja posts em torno de um evento ou webinar.

**Quando usar.** Três semanas antes de um evento.

**O que colar.** O arquivo de Contexto da Marca. Dados do evento.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill LI-11, Event Promotion Plan.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill planeja
posts em torno de um evento ou webinar.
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
1. Tabela: Dia, Post, Formato.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (LI-14) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: dados do evento.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeje posts em torno de um evento ou webinar.
4. Preencha a saída: tabela: Dia, Post, Formato.
5. Execute as três verificações e passe o resultado para LI-14.

**Modelo de saída.** Tabela: Dia, Post, Formato. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os dados do evento da Forkcast. Saída: tabela: Dia, Post, Formato, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e os dados do evento.

**Passa para.** LI-14 Plano Semanal de LinkedIn.

### LI-12 Auditoria de Perfil no LinkedIn

**Para que serve.** Revisa o perfil do fundador.

**Quando usar.** Todo trimestre.

**O que colar.** O arquivo de Contexto da Marca. Texto do perfil.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill LI-12, LinkedIn Profile
Audit.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill revisa o
perfil do fundador.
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
1. Tabela: Seção, Atual, Reescrita.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (LI-13) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: texto do perfil.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: revise o perfil do fundador.
4. Preencha a saída: tabela: Seção, Atual, Reescrita.
5. Execute as três verificações e passe o resultado para LI-13.

**Modelo de saída.** Tabela: Seção, Atual, Reescrita. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o texto do perfil da Forkcast. Saída: tabela: Seção, Atual, Reescrita, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e o texto do perfil.

**Passa para.** LI-13 Reescrita de Título e Sobre.

### LI-13 Reescrita de Título e Sobre

**Para que serve.** Reescreve o título (headline) e a seção Sobre.

**Quando usar.** Depois da auditoria do perfil.

**O que colar.** O arquivo de Contexto da Marca. Texto atual e público.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill LI-13, Headline and About
Rewrite.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill reescreve
o título (headline) e a seção Sobre.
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
1. Três títulos (headlines) e uma seção Sobre.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (LI-02) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: texto atual e público.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: reescreva o título (headline) e a seção Sobre.
4. Preencha a saída: três títulos (headlines) e uma seção Sobre.
5. Execute as três verificações e passe o resultado para LI-02.

**Modelo de saída.** Três títulos (headlines) e uma seção Sobre. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o texto atual e o público da Forkcast. Saída: três títulos (headlines) e uma seção Sobre, preenchidos para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e o texto atual e o público.

**Passa para.** LI-02 Redator de Posts do Fundador.

### LI-14 Plano Semanal de LinkedIn

**Para que serve.** Planeja a semana de posts e comentários no LinkedIn.

**Quando usar.** Toda segunda-feira.

**O que colar.** O arquivo de Contexto da Marca. Ideias e calendário.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill LI-14, Weekly LinkedIn Plan.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill planeja a
semana de posts e comentários no LinkedIn.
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
1. Tabela: Dia, Post, Bloco de comentários, Responsável.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (LI-02) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: ideias e calendário.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeje a semana de posts e comentários no LinkedIn.
4. Preencha a saída: tabela: Dia, Post, Bloco de comentários, Responsável.
5. Execute as três verificações e passe o resultado para LI-02.

**Modelo de saída.** Tabela: Dia, Post, Bloco de comentários, Responsável. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais as ideias e o calendário da Forkcast. Saída: tabela: Dia, Post, Bloco de comentários, Responsável, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e as ideias e o calendário.

**Passa para.** LI-02 Redator de Posts do Fundador.

### LI-15 Revisão de Post no LinkedIn

**Para que serve.** Revisa um post do LinkedIn antes de ir ao ar.

**Quando usar.** Antes de cada post.

**O que colar.** O arquivo de Contexto da Marca. Rascunho do post.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill LI-15, LinkedIn Post Review.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill revisa um
post do LinkedIn antes de ir ao ar.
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
1. Veredito com ajustes: Hook, História, Clareza, Fechamento.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (AR-02) e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: rascunho do post.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: revise um post do LinkedIn antes de ir ao ar.
4. Preencha a saída: veredito com ajustes: Hook, História, Clareza, Fechamento.
5. Execute as três verificações e passe o resultado para AR-02.

**Modelo de saída.** Veredito com ajustes: Hook, História, Clareza, Fechamento. Depois Faltando, A pessoa decide e Próximo.

**Exemplo resolvido (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o rascunho do post da Forkcast. Saída: veredito com ajustes: Hook, História, Clareza, Fechamento, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** A skill pede o arquivo de Contexto da Marca e o rascunho do post.

**Passa para.** AR-02 Revisão de Desempenho de Post.

