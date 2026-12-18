## Análises e relatórios

Lê os números, roda testes e diz o que publicar mais.

### AR-01 Especificação de KPIs Sociais

**Para que serve.** Define cada métrica e como ela é lida.

**Quando usar.** Antes de começar a reportar.

**O que colar.** O arquivo de Contexto da Marca. Plataformas e metas.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill AR-01, Especificação de KPIs Sociais.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill define cada
métrica e como ela é lida.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que passar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme que publicou,
respondeu ou viu qualquer conta. Mantenha separados os números orgânicos
e os pagos. Escreva frases simples, com menos de 25 palavras. Sem
travessões.

Responda com:
1. Tabela: Métrica, Definição, Fonte, Meta.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (AR-09) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: plataformas e metas.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: definir cada métrica e como ela é lida.
4. Preencha a saída: tabela: Métrica, Definição, Fonte, Meta.
5. Rode as três verificações e passe o resultado para a AR-09.

**Modelo de saída.** Tabela: Métrica, Definição, Fonte, Meta. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais as plataformas e metas da Forkcast. Saída: tabela: Métrica, Definição, Fonte, Meta, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e as plataformas e metas.

**Passa para.** AR-09 Relatório Semanal de Redes Sociais.

### AR-02 Revisão de Desempenho de Post

**Para que serve.** Compara uma publicação com a sua mediana.

**Quando usar.** Depois que a publicação completar 48 horas no ar.

**O que colar.** O arquivo de Contexto da Marca. Números da publicação e medianas.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill AR-02, Revisão de Desempenho de
Post.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill compara uma
publicação com a sua mediana.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que passar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme que publicou,
respondeu ou viu qualquer conta. Mantenha separados os números orgânicos
e os pagos. Escreva frases simples, com menos de 25 palavras. Sem
travessões.

Responda com:
1. Tabela: Métrica, Publicação, Mediana, Veredito, Lição.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (AR-03) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: números da publicação e medianas.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: comparar uma publicação com a sua mediana.
4. Preencha a saída: tabela: Métrica, Publicação, Mediana, Veredito, Lição.
5. Rode as três verificações e passe o resultado para a AR-03.

**Modelo de saída.** Tabela: Métrica, Publicação, Mediana, Veredito, Lição. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os números da publicação e as medianas da Forkcast. Saída: tabela: Métrica, Publicação, Mediana, Veredito, Lição, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e os números da publicação e as medianas.

**Passa para.** AR-03 Localizador de Formatos Vencedores.

### AR-03 Localizador de Formatos Vencedores

**Para que serve.** Descobre quais formatos e pilares superam a mediana.

**Quando usar.** Toda semana.

**O que colar.** O arquivo de Contexto da Marca. Últimas 30 publicações com formato e números.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill AR-03, Localizador de Formatos
Vencedores.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill descobre
quais formatos e pilares superam a mediana.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que passar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme que publicou,
respondeu ou viu qualquer conta. Mantenha separados os números orgânicos
e os pagos. Escreva frases simples, com menos de 25 palavras. Sem
travessões.

Responda com:
1. Tabela: Formato, Publicações, Resultado mediano, Veredito.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (CL-02) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: últimas 30 publicações com formato e números.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: descobrir quais formatos e pilares superam a mediana.
4. Preencha a saída: tabela: Formato, Publicações, Resultado mediano, Veredito.
5. Rode as três verificações e passe o resultado para a CL-02.

**Modelo de saída.** Tabela: Formato, Publicações, Resultado mediano, Veredito. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais as últimas 30 publicações com formato e números da Forkcast. Saída: tabela: Formato, Publicações, Resultado mediano, Veredito, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e as últimas 30 publicações com formato e números.

**Passa para.** CL-02 Plano Semanal de Conteúdo.

### AR-04 Revisão de Desempenho de Hooks

**Para que serve.** Compara hooks pelos números iniciais de visualização ou leitura.

**Quando usar.** Toda semana.

**O que colar.** O arquivo de Contexto da Marca. Hooks e números iniciais.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill AR-04, Revisão de Desempenho de
Hooks.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill compara
hooks pelos números iniciais de visualização ou leitura.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que passar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme que publicou,
respondeu ou viu qualquer conta. Mantenha separados os números orgânicos
e os pagos. Escreva frases simples, com menos de 25 palavras. Sem
travessões.

Responda com:
1. Tabela: Hook, Tipo, Número inicial, Veredito.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (CW-02) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: hooks e números iniciais.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: comparar hooks pelos números iniciais de visualização ou leitura.
4. Preencha a saída: tabela: Hook, Tipo, Número inicial, Veredito.
5. Rode as três verificações e passe o resultado para a CW-02.

**Modelo de saída.** Tabela: Hook, Tipo, Número inicial, Veredito. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os hooks e números iniciais da Forkcast. Saída: tabela: Hook, Tipo, Número inicial, Veredito, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e os hooks e números iniciais.

**Passa para.** CW-02 Banco de Hooks.

### AR-05 Notas do Gráfico de Retenção

**Para que serve.** Lê em que ponto os espectadores abandonam o vídeo.

**Quando usar.** Em todo vídeo do qual vale a pena aprender.

**O que colar.** O arquivo de Contexto da Marca. Notas de retenção por segundo.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill AR-05, Notas do Gráfico de
Retenção.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill lê em que
ponto os espectadores abandonam o vídeo.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que passar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme que publicou,
respondeu ou viu qualquer conta. Mantenha separados os números orgânicos
e os pagos. Escreva frases simples, com menos de 25 palavras. Sem
travessões.

Responda com:
1. Tabela: Segundo, Queda, Causa provável, Correção.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (TT-02) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: notas de retenção por segundo.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: ler em que ponto os espectadores abandonam o vídeo.
4. Preencha a saída: tabela: Segundo, Queda, Causa provável, Correção.
5. Rode as três verificações e passe o resultado para a TT-02.

**Modelo de saída.** Tabela: Segundo, Queda, Causa provável, Correção. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais as notas de retenção por segundo da Forkcast. Saída: tabela: Segundo, Queda, Causa provável, Correção, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e as notas de retenção por segundo.

**Passa para.** TT-02 Redator de Hooks para TikTok.

### AR-06 Teste de Horário de Postagem

**Para que serve.** Testa horários de postagem de forma limpa.

**Quando usar.** Uma vez por trimestre.

**O que colar.** O arquivo de Contexto da Marca. Horários atuais e resultados.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill AR-06, Teste de Horário de
Postagem.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill testa
horários de postagem de forma limpa.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que passar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme que publicou,
respondeu ou viu qualquer conta. Mantenha separados os números orgânicos
e os pagos. Escreva frases simples, com menos de 25 palavras. Sem
travessões.

Responda com:
1. Plano: Horários, Semanas, Regra de decisão.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (AR-12) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: horários atuais e resultados.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: testar horários de postagem de forma limpa.
4. Preencha a saída: plano: Horários, Semanas, Regra de decisão.
5. Rode as três verificações e passe o resultado para a AR-12.

**Modelo de saída.** Plano: Horários, Semanas, Regra de decisão. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os horários atuais e resultados da Forkcast. Saída: plano: Horários, Semanas, Regra de decisão, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e os horários atuais e resultados.

**Passa para.** AR-12 Registro de Testes Sociais.

### AR-07 Revisão de Crescimento de Seguidores

**Para que serve.** Revisa a variação de seguidores e de onde ela veio.

**Quando usar.** Todo mês.

**O que colar.** O arquivo de Contexto da Marca. Números de seguidores e publicações de maior destaque.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill AR-07, Revisão de Crescimento de
Seguidores.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill revisa a
variação de seguidores e de onde ela veio.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que passar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme que publicou,
respondeu ou viu qualquer conta. Mantenha separados os números orgânicos
e os pagos. Escreva frases simples, com menos de 25 palavras. Sem
travessões.

Responda com:
1. Tabela: Plataforma, Variação, Publicações de origem, Observação.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (AR-10) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: números de seguidores e publicações de maior destaque.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: revisar a variação de seguidores e de onde ela veio.
4. Preencha a saída: tabela: Plataforma, Variação, Publicações de origem, Observação.
5. Rode as três verificações e passe o resultado para a AR-10.

**Modelo de saída.** Tabela: Plataforma, Variação, Publicações de origem, Observação. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os números de seguidores e as publicações de maior destaque da Forkcast. Saída: tabela: Plataforma, Variação, Publicações de origem, Observação, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e os números de seguidores e as publicações de maior destaque.

**Passa para.** AR-10 Revisão Mensal de Redes Sociais.

### AR-08 Rastreamento de Cliques e Conversões

**Para que serve.** Configura links e tags para medir cliques e cadastros.

**Quando usar.** Antes de qualquer campanha.

**O que colar.** O arquivo de Contexto da Marca. Links e metas.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill AR-08, Rastreamento de Cliques e
Conversões.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill configura
links e tags para medir cliques e cadastros.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que passar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme que publicou,
respondeu ou viu qualquer conta. Mantenha separados os números orgânicos
e os pagos. Escreva frases simples, com menos de 25 palavras. Sem
travessões.

Responda com:
1. Tabela: Publicação, Link, Tag, Meta.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (AR-10) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: links e metas.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: configurar links e tags para medir cliques e cadastros.
4. Preencha a saída: tabela: Publicação, Link, Tag, Meta.
5. Rode as três verificações e passe o resultado para a AR-10.

**Modelo de saída.** Tabela: Publicação, Link, Tag, Meta. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os links e metas da Forkcast. Saída: tabela: Publicação, Link, Tag, Meta, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e os links e metas.

**Passa para.** AR-10 Revisão Mensal de Redes Sociais.

### AR-09 Relatório Semanal de Redes Sociais

**Para que serve.** Resume a semana em uma página.

**Quando usar.** Toda segunda-feira.

**O que colar.** O arquivo de Contexto da Marca. Números da semana.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill AR-09, Relatório Semanal de Redes
Sociais.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill resume a
semana em uma página.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que passar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme que publicou,
respondeu ou viu qualquer conta. Mantenha separados os números orgânicos
e os pagos. Escreva frases simples, com menos de 25 palavras. Sem
travessões.

Responda com:
1. Relatório: Manchete, Três melhores, Três piores, Decisões.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (AR-03, CL-02) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: números da semana.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: resumir a semana em uma página.
4. Preencha a saída: relatório: Manchete, Três melhores, Três piores, Decisões.
5. Rode as três verificações e passe o resultado para a AR-03 e a CL-02.

**Modelo de saída.** Relatório: Manchete, Três melhores, Três piores, Decisões. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os números da semana da Forkcast. Saída: relatório: Manchete, Três melhores, Três piores, Decisões, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e os números da semana.

**Passa para.** AR-03 Localizador de Formatos Vencedores, CL-02 Plano Semanal de Conteúdo.

### AR-10 Revisão Mensal de Redes Sociais

**Para que serve.** Revisa o mês em relação às metas.

**Quando usar.** Todo mês.

**O que colar.** O arquivo de Contexto da Marca. Números do mês e metas.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill AR-10, Revisão Mensal de Redes
Sociais.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill revisa o
mês em relação às metas.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que passar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme que publicou,
respondeu ou viu qualquer conta. Mantenha separados os números orgânicos
e os pagos. Escreva frases simples, com menos de 25 palavras. Sem
travessões.

Responda com:
1. Relatório: Situação das metas, Lições, Mudanças.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (SS-15) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: números do mês e metas.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: revisar o mês em relação às metas.
4. Preencha a saída: relatório: Situação das metas, Lições, Mudanças.
5. Rode as três verificações e passe o resultado para a SS-15.

**Modelo de saída.** Relatório: Situação das metas, Lições, Mudanças. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os números do mês e as metas da Forkcast. Saída: relatório: Situação das metas, Lições, Mudanças, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e os números do mês e metas.

**Passa para.** SS-15 Revisão da Estratégia.

### AR-11 Benchmark de Concorrentes

**Para que serve.** Compara os seus números públicos com os dos rivais que você acompanha.

**Quando usar.** Todo trimestre.

**O que colar.** O arquivo de Contexto da Marca. Números públicos que você anotou.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill AR-11, Benchmark de Concorrentes.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill compara os
meus números públicos com os dos rivais que acompanho.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que passar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme que publicou,
respondeu ou viu qualquer conta. Mantenha separados os números orgânicos
e os pagos. Escreva frases simples, com menos de 25 palavras. Sem
travessões.

Responda com:
1. Tabela: Conta, Publicações, Formatos, Notas de engajamento.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (SS-06) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: números públicos que você anotou.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: comparar os seus números públicos com os dos rivais que você acompanha.
4. Preencha a saída: tabela: Conta, Publicações, Formatos, Notas de engajamento.
5. Rode as três verificações e passe o resultado para a SS-06.

**Modelo de saída.** Tabela: Conta, Publicações, Formatos, Notas de engajamento. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os números públicos anotados para a Forkcast. Saída: tabela: Conta, Publicações, Formatos, Notas de engajamento, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e os números públicos que você anotou.

**Passa para.** SS-06 Análise de Concorrentes nas Redes.

### AR-12 Registro de Testes Sociais

**Para que serve.** Mantém um registro de todo teste feito nas redes sociais.

**Quando usar.** De forma contínua.

**O que colar.** O arquivo de Contexto da Marca. Detalhes do teste.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill AR-12, Registro de Testes Sociais.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill mantém um
registro de todo teste feito nas redes sociais.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que passar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme que publicou,
respondeu ou viu qualquer conta. Mantenha separados os números orgânicos
e os pagos. Escreva frases simples, com menos de 25 palavras. Sem
travessões.

Responda com:
1. Tabela: Teste, Mudança, Início, Resultado, Decisão.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (AR-13) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: detalhes do teste.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: manter um registro de todo teste feito nas redes sociais.
4. Preencha a saída: tabela: Teste, Mudança, Início, Resultado, Decisão.
5. Rode as três verificações e passe o resultado para a AR-13.

**Modelo de saída.** Tabela: Teste, Mudança, Início, Resultado, Decisão. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os detalhes do teste da Forkcast. Saída: tabela: Teste, Mudança, Início, Resultado, Decisão, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e os detalhes do teste.

**Passa para.** AR-13 Planejador de Experimentos.

### AR-13 Planejador de Experimentos

**Para que serve.** Desenha um teste limpo para as redes sociais.

**Quando usar.** Antes de mudar um hábito.

**O que colar.** O arquivo de Contexto da Marca. A pergunta.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill AR-13, Planejador de Experimentos.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill desenha um
teste limpo para as redes sociais.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que passar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme que publicou,
respondeu ou viu qualquer conta. Mantenha separados os números orgânicos
e os pagos. Escreva frases simples, com menos de 25 palavras. Sem
travessões.

Responda com:
1. Plano: Pergunta, Mudança, Controle, Duração, Regra de decisão.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (AR-12) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: a pergunta.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: desenhar um teste limpo para as redes sociais.
4. Preencha a saída: plano: Pergunta, Mudança, Controle, Duração, Regra de decisão.
5. Rode as três verificações e passe o resultado para a AR-12.

**Modelo de saída.** Plano: Pergunta, Mudança, Controle, Duração, Regra de decisão. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais a pergunta da Forkcast. Saída: plano: Pergunta, Mudança, Controle, Duração, Regra de decisão, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e a pergunta.

**Passa para.** AR-12 Registro de Testes Sociais.

### AR-14 Seletor de Impulsionamento

**Para que serve.** Escolhe quais publicações orgânicas impulsionar com mídia paga.

**Quando usar.** Toda semana.

**O que colar.** O arquivo de Contexto da Marca. Resultados e orçamento.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill AR-14, Seletor de Impulsionamento.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill escolhe
quais publicações orgânicas impulsionar com mídia paga.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que passar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme que publicou,
respondeu ou viu qualquer conta. Mantenha separados os números orgânicos
e os pagos. Escreva frases simples, com menos de 25 palavras. Sem
travessões.

Responda com:
1. Tabela: Publicação, Por quê, Orçamento, Regra de parada.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (CR-15) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: resultados e orçamento.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escolher quais publicações orgânicas impulsionar com mídia paga.
4. Preencha a saída: tabela: Publicação, Por quê, Orçamento, Regra de parada.
5. Rode as três verificações e passe o resultado para a CR-15.

**Modelo de saída.** Tabela: Publicação, Por quê, Orçamento, Regra de parada. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os resultados e o orçamento da Forkcast. Saída: tabela: Publicação, Por quê, Orçamento, Regra de parada, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e os resultados e o orçamento.

**Passa para.** CR-15 Repasse do Orgânico para o Pago.

### AR-15 Roadmap Social

**Para que serve.** Define as prioridades do próximo trimestre.

**Quando usar.** No fim de cada trimestre.

**O que colar.** O arquivo de Contexto da Marca. Revisões e metas.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill AR-15, Roadmap Social.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill define as
prioridades do próximo trimestre.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e diga
o que passar a medir. Declare cada premissa em uma linha. Não invente
visualizações, seguidores, resultados, taxas ou dados. Nunca prometa
visualizações, seguidores, alcance ou vendas. Nunca afirme que publicou,
respondeu ou viu qualquer conta. Mantenha separados os números orgânicos
e os pagos. Escreva frases simples, com menos de 25 palavras. Sem
travessões.

Responda com:
1. Tabela: Prioridade, Por quê, Responsável, Prazo.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (SS-08) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: revisões e metas.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: definir as prioridades do próximo trimestre.
4. Preencha a saída: tabela: Prioridade, Por quê, Responsável, Prazo.
5. Rode as três verificações e passe o resultado para a SS-08.

**Modelo de saída.** Tabela: Prioridade, Por quê, Responsável, Prazo. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais as revisões e metas da Forkcast. Saída: tabela: Prioridade, Por quê, Responsável, Prazo, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e as revisões e metas.

**Passa para.** SS-08 Plano Social Trimestral.

