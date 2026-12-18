## Análise de Dados e Equipe

Lê os números, roda testes e organiza as pessoas que fazem o conteúdo.

### AT-01 Especificação de KPIs de Conteúdo

**Para que serve.** Define cada métrica e como ela é lida.

**Quando usar.** Antes de reportar.

**O que colar.** O arquivo de Contexto de Marca. Plataformas e metas.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill AT-01, Especificação de KPIs de Conteúdo.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill define cada métrica e como ela é lida.
Use apenas o meu arquivo de Contexto de Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Métrica, Definição, Fonte, Meta.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de AT-06 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: plataformas e metas.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: define cada métrica e como ela é lida.
4. Preencha a saída: tabela: Métrica, Definição, Fonte, Meta.
5. Rode as três verificações e passe o resultado para AT-06.

**Modelo de saída.** Tabela: Métrica, Definição, Fonte, Meta. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais plataformas e metas da Forkcast. Saída: tabela: Métrica, Definição, Fonte, Meta, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e plataformas e metas.

**Passa o bastão para.** AT-06 Relatório Semanal de Conteúdo.

### AT-02 Análise de Desempenho de Post

**Para que serve.** Compara um post com a sua mediana.

**Quando usar.** Depois de cada post completar 48 horas no ar.

**O que colar.** O arquivo de Contexto de Marca. Números do post e suas medianas.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill AT-02, Análise de Desempenho de Post.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill compara um post com a sua mediana.
Use apenas o meu arquivo de Contexto de Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Métrica, Post, Mediana, Veredito, Lição.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de AT-04 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: números do post e suas medianas.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: compara um post com a sua mediana.
4. Preencha a saída: tabela: Métrica, Post, Mediana, Veredito, Lição.
5. Rode as três verificações e passe o resultado para AT-04.

**Modelo de saída.** Tabela: Métrica, Post, Mediana, Veredito, Lição. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais números do post e suas medianas da Forkcast. Saída: tabela: Métrica, Post, Mediana, Veredito, Lição, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e números do post e suas medianas.

**Passa o bastão para.** AT-04 Localizador de Formatos Vencedores.

### AT-03 Notas do Gráfico de Retenção

**Para que serve.** Lê em que ponto os espectadores abandonam um vídeo.

**Quando usar.** Em todo vídeo do qual vale aprender.

**O que colar.** O arquivo de Contexto de Marca. Notas de retenção por segundo.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill AT-03, Notas do Gráfico de Retenção.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill lê em que ponto os espectadores abandonam um vídeo.
Use apenas o meu arquivo de Contexto de Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Segundo, Queda, Causa provável, Correção.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de SV-02, SV-14 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: notas de retenção por segundo.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: lê em que ponto os espectadores abandonam um vídeo.
4. Preencha a saída: tabela: Segundo, Queda, Causa provável, Correção.
5. Rode as três verificações e passe o resultado para SV-02, SV-14.

**Modelo de saída.** Tabela: Segundo, Queda, Causa provável, Correção. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais notas de retenção por segundo da Forkcast. Saída: tabela: Segundo, Queda, Causa provável, Correção, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e notas de retenção por segundo.

**Passa o bastão para.** SV-02 Briefing do Primeiro Frame, SV-14 Ideias de Loop.

### AT-04 Localizador de Formatos Vencedores

**Para que serve.** Encontra quais formatos e pilares superam a mediana.

**Quando usar.** Semanalmente.

**O que colar.** O arquivo de Contexto de Marca. Últimos 30 posts com formato e números.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill AT-04, Localizador de Formatos Vencedores.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill encontra quais formatos e pilares superam a mediana.
Use apenas o meu arquivo de Contexto de Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Formato, Posts, Resultado mediano, Veredito.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de ED-02, SV-10 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: últimos 30 posts com formato e números.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: encontra quais formatos e pilares superam a mediana.
4. Preencha a saída: tabela: Formato, Posts, Resultado mediano, Veredito.
5. Rode as três verificações e passe o resultado para ED-02, SV-10.

**Modelo de saída.** Tabela: Formato, Posts, Resultado mediano, Veredito. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais últimos 30 posts com formato e números da Forkcast. Saída: tabela: Formato, Posts, Resultado mediano, Veredito, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e últimos 30 posts com formato e números.

**Passa o bastão para.** ED-02 Plano Semanal de Conteúdo, SV-10 Biblioteca de Formatos.

### AT-05 Notas de Atribuição de Conteúdo

**Para que serve.** Anota qual conteúdo levou a cadastros ou vendas.

**Quando usar.** Mensalmente.

**O que colar.** O arquivo de Contexto de Marca. Origens dos cadastros e respostas de pesquisa.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill AT-05, Notas de Atribuição de Conteúdo.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill anota qual conteúdo levou a cadastros ou vendas.
Use apenas o meu arquivo de Contexto de Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Conteúdo, Sinal, Força, Observação.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de AT-10 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: origens dos cadastros e respostas de pesquisa.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: anota qual conteúdo levou a cadastros ou vendas.
4. Preencha a saída: tabela: Conteúdo, Sinal, Força, Observação.
5. Rode as três verificações e passe o resultado para AT-10.

**Modelo de saída.** Tabela: Conteúdo, Sinal, Força, Observação. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais origens dos cadastros e respostas de pesquisa da Forkcast. Saída: tabela: Conteúdo, Sinal, Força, Observação, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e origens dos cadastros e respostas de pesquisa.

**Passa o bastão para.** AT-10 Checagem de ROI de Conteúdo.

### AT-06 Relatório Semanal de Conteúdo

**Para que serve.** Resume a semana em uma página.

**Quando usar.** Toda segunda-feira.

**O que colar.** O arquivo de Contexto de Marca. Números e anotações da semana.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill AT-06, Relatório Semanal de Conteúdo.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill resume a semana em uma página.
Use apenas o meu arquivo de Contexto de Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Relatório: Manchete, Três melhores, Três piores, Decisões.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de AT-04, ED-02 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: números e anotações da semana.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: resume a semana em uma página.
4. Preencha a saída: relatório: Manchete, Três melhores, Três piores, Decisões.
5. Rode as três verificações e passe o resultado para AT-04, ED-02.

**Modelo de saída.** Relatório: Manchete, Três melhores, Três piores, Decisões. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais números e anotações da semana da Forkcast. Saída: relatório: Manchete, Três melhores, Três piores, Decisões, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e números e anotações da semana.

**Passa o bastão para.** AT-04 Localizador de Formatos Vencedores, ED-02 Plano Semanal de Conteúdo.

### AT-07 Revisão Mensal de Conteúdo

**Para que serve.** Revisa o mês em relação às metas.

**Quando usar.** Mensalmente.

**O que colar.** O arquivo de Contexto de Marca. Números do mês e metas.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill AT-07, Revisão Mensal de Conteúdo.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill revisa o mês em relação às metas.
Use apenas o meu arquivo de Contexto de Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Relatório: Status das metas, Lições, Mudanças para o próximo mês.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CS-15 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: números do mês e metas.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: revisa o mês em relação às metas.
4. Preencha a saída: relatório: Status das metas, Lições, Mudanças para o próximo mês.
5. Rode as três verificações e passe o resultado para CS-15.

**Modelo de saída.** Relatório: Status das metas, Lições, Mudanças para o próximo mês. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais números do mês e metas da Forkcast. Saída: relatório: Status das metas, Lições, Mudanças para o próximo mês, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e números do mês e metas.

**Passa o bastão para.** CS-15 Revisão de Estratégia.

### AT-08 Registro de Testes

**Para que serve.** Mantém um registro de cada teste de conteúdo.

**Quando usar.** Continuamente.

**O que colar.** O arquivo de Contexto de Marca. Detalhes e resultados dos testes.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill AT-08, Registro de Testes.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill mantém um registro de cada teste de conteúdo.
Use apenas o meu arquivo de Contexto de Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Teste, Mudança, Início, Resultado, Decisão.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de AT-09 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: detalhes e resultados dos testes.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: mantém um registro de cada teste de conteúdo.
4. Preencha a saída: tabela: Teste, Mudança, Início, Resultado, Decisão.
5. Rode as três verificações e passe o resultado para AT-09.

**Modelo de saída.** Tabela: Teste, Mudança, Início, Resultado, Decisão. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais detalhes e resultados dos testes da Forkcast. Saída: tabela: Teste, Mudança, Início, Resultado, Decisão, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e detalhes e resultados dos testes.

**Passa o bastão para.** AT-09 Planejador de Experimentos.

### AT-09 Planejador de Experimentos

**Para que serve.** Desenha um teste de conteúdo bem feito.

**Quando usar.** Antes de mudar um formato ou hábito.

**O que colar.** O arquivo de Contexto de Marca. A pergunta a responder.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill AT-09, Planejador de Experimentos.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill desenha um teste de conteúdo bem feito.
Use apenas o meu arquivo de Contexto de Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Plano: Pergunta, Mudança, Controle, Duração, Regra de decisão.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de AT-08 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: a pergunta a responder.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: desenha um teste de conteúdo bem feito.
4. Preencha a saída: plano: Pergunta, Mudança, Controle, Duração, Regra de decisão.
5. Rode as três verificações e passe o resultado para AT-08.

**Modelo de saída.** Plano: Pergunta, Mudança, Controle, Duração, Regra de decisão. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais a pergunta a responder da Forkcast. Saída: plano: Pergunta, Mudança, Controle, Duração, Regra de decisão, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e a pergunta a responder.

**Passa o bastão para.** AT-08 Registro de Testes.

### AT-10 Checagem de ROI de Conteúdo

**Para que serve.** Compara o custo do conteúdo com os resultados que ele mostra.

**Quando usar.** Trimestralmente.

**O que colar.** O arquivo de Contexto de Marca. Custos e resultados.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill AT-10, Checagem de ROI de Conteúdo.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill compara o custo do conteúdo com os resultados que ele mostra.
Use apenas o meu arquivo de Contexto de Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Linha, Custo, Resultado, Veredito.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CS-10 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: custos e resultados.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: compara o custo do conteúdo com os resultados que ele mostra.
4. Preencha a saída: tabela: Linha, Custo, Resultado, Veredito.
5. Rode as três verificações e passe o resultado para CS-10.

**Modelo de saída.** Tabela: Linha, Custo, Resultado, Veredito. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais custos e resultados da Forkcast. Saída: tabela: Linha, Custo, Resultado, Veredito, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e custos e resultados.

**Passa o bastão para.** CS-10 Orçamento de Conteúdo.

### AT-11 Briefing para Freelancer

**Para que serve.** Passa o briefing a um redator, editor ou designer freelancer.

**Quando usar.** Ao contratar ajuda.

**O que colar.** O arquivo de Contexto de Marca. Tarefa, orçamento, prazo.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill AT-11, Briefing para Freelancer.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill passa o briefing a um redator, editor ou designer freelancer.
Use apenas o meu arquivo de Contexto de Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Briefing: Tarefa, Padrões, Arquivos, Prazo, Pagamento.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de AT-14 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: tarefa, orçamento, prazo.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: passa o briefing a um redator, editor ou designer freelancer.
4. Preencha a saída: briefing: Tarefa, Padrões, Arquivos, Prazo, Pagamento.
5. Rode as três verificações e passe o resultado para AT-14.

**Modelo de saída.** Briefing: Tarefa, Padrões, Arquivos, Prazo, Pagamento. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais tarefa, orçamento, prazo da Forkcast. Saída: briefing: Tarefa, Padrões, Arquivos, Prazo, Pagamento, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e tarefa, orçamento, prazo.

**Passa o bastão para.** AT-14 Fluxo de Trabalho da Equipe.

### AT-12 Briefing para Agência

**Para que serve.** Passa o briefing de um trabalho de conteúdo a uma agência.

**Quando usar.** Antes das conversas com agências.

**O que colar.** O arquivo de Contexto de Marca. Metas, orçamento, escopo.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill AT-12, Briefing para Agência.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill passa o briefing de um trabalho de conteúdo a uma agência.
Use apenas o meu arquivo de Contexto de Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Briefing: Meta, Escopo, Orçamento, Cronograma, Medidas.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de AT-14 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: metas, orçamento, escopo.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: passa o briefing de um trabalho de conteúdo a uma agência.
4. Preencha a saída: briefing: Meta, Escopo, Orçamento, Cronograma, Medidas.
5. Rode as três verificações e passe o resultado para AT-14.

**Modelo de saída.** Briefing: Meta, Escopo, Orçamento, Cronograma, Medidas. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais metas, orçamento, escopo da Forkcast. Saída: briefing: Meta, Escopo, Orçamento, Cronograma, Medidas, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e metas, orçamento, escopo.

**Passa o bastão para.** AT-14 Fluxo de Trabalho da Equipe.

### AT-13 Scorecard de Contratação de Conteúdo

**Para que serve.** Pontua candidatos a uma vaga de conteúdo.

**Quando usar.** Ao contratar.

**O que colar.** O arquivo de Contexto de Marca. Vaga e anotações sobre os candidatos.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill AT-13, Scorecard de Contratação de Conteúdo.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill pontua candidatos a uma vaga de conteúdo.
Use apenas o meu arquivo de Contexto de Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Habilidade, Peso, Nota, Observação.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de AT-14 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: vaga e anotações sobre os candidatos.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: pontua candidatos a uma vaga de conteúdo.
4. Preencha a saída: tabela: Habilidade, Peso, Nota, Observação.
5. Rode as três verificações e passe o resultado para AT-14.

**Modelo de saída.** Tabela: Habilidade, Peso, Nota, Observação. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais vaga e anotações sobre os candidatos da Forkcast. Saída: tabela: Habilidade, Peso, Nota, Observação, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e vaga e anotações sobre os candidatos.

**Passa o bastão para.** AT-14 Fluxo de Trabalho da Equipe.

### AT-14 Fluxo de Trabalho da Equipe

**Para que serve.** Mapeia quem faz o quê, da ideia à publicação.

**Quando usar.** Quando o trabalho travar.

**O que colar.** O arquivo de Contexto de Marca. Equipe e ferramentas.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill AT-14, Fluxo de Trabalho da Equipe.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill mapeia quem faz o quê, da ideia à publicação.
Use apenas o meu arquivo de Contexto de Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Etapa, Responsável, Entrada, Saída, Prazo.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de ED-13 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: equipe e ferramentas.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: mapeia quem faz o quê, da ideia à publicação.
4. Preencha a saída: tabela: Etapa, Responsável, Entrada, Saída, Prazo.
5. Rode as três verificações e passe o resultado para ED-13.

**Modelo de saída.** Tabela: Etapa, Responsável, Entrada, Saída, Prazo. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais equipe e ferramentas da Forkcast. Saída: tabela: Etapa, Responsável, Entrada, Saída, Prazo, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e equipe e ferramentas.

**Passa o bastão para.** ED-13 Fluxo de Aprovação.

### AT-15 Roadmap de Conteúdo

**Para que serve.** Define as prioridades de conteúdo do próximo trimestre.

**Quando usar.** No fim de cada trimestre.

**O que colar.** O arquivo de Contexto de Marca. Revisões e metas.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill AT-15, Roadmap de Conteúdo.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill define as prioridades de conteúdo do próximo trimestre.
Use apenas o meu arquivo de Contexto de Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que começar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme ter
publicado, respondido ou visto qualquer conta. Mantenha separados os
números orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Prioridade, Por quê, Responsável, Prazo.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CS-08 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: revisões e metas.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: define as prioridades de conteúdo do próximo trimestre.
4. Preencha a saída: tabela: Prioridade, Por quê, Responsável, Prazo.
5. Rode as três verificações e passe o resultado para CS-08.

**Modelo de saída.** Tabela: Prioridade, Por quê, Responsável, Prazo. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais revisões e metas da Forkcast. Saída: tabela: Prioridade, Por quê, Responsável, Prazo, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e revisões e metas.

**Passa o bastão para.** CS-08 Plano Trimestral de Conteúdo.
