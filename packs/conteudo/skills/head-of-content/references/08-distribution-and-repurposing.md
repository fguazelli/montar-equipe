## Distribuição e Reaproveitamento

Gera mais alcance de cada peça, adaptando-a a cada canal.

### DR-01 Uma Peça em Todo Lugar

**Para que serve.** Transforma uma peça principal em uma semana de posts.

**Quando usar.** Depois de cada peça principal.

**O que colar.** O arquivo de Contexto da Marca. A peça principal e a lista de canais.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill DR-01, Uma Peça em Todo Lugar.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill transforma uma peça principal em uma semana de posts.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Tabela: Dia, Plataforma, Formato, Ângulo, Status.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de DR-06, DR-07 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: a peça principal e a lista de canais.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: transforma uma peça principal em uma semana de posts.
4. Preencha a saída: tabela: Dia, Plataforma, Formato, Ângulo, Status.
5. Rode as três verificações e depois passe o resultado para DR-06, DR-07.

**Modelo de saída.** Tabela: Dia, Plataforma, Formato, Ângulo, Status. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais a peça principal e a lista de canais para a Forkcast. Saída: tabela: Dia, Plataforma, Formato, Ângulo, Status, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e a peça principal e a lista de canais.

**Passa para.** DR-06 Adaptador de Legendas, DR-07 Plano de Publicação Cruzada.

### DR-02 Caçador de Cortes

**Para que serve.** Encontra os momentos mais fortes de um vídeo longo ou palestra.

**Quando usar.** Depois de qualquer gravação longa.

**O que colar.** O arquivo de Contexto da Marca. Transcrição com marcações de tempo.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill DR-02, Caçador de Cortes.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill encontra os momentos mais fortes de um vídeo longo ou palestra.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Tabela: Início, Fim, Trecho, Por que funciona, Frase de hook.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de DR-03 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: transcrição com marcações de tempo.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: encontra os momentos mais fortes de um vídeo longo ou palestra.
4. Preencha a saída: tabela: Início, Fim, Trecho, Por que funciona, Frase de hook.
5. Rode as três verificações e depois passe o resultado para DR-03.

**Modelo de saída.** Tabela: Início, Fim, Trecho, Por que funciona, Frase de hook. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais transcrição com marcações de tempo para a Forkcast. Saída: tabela: Início, Fim, Trecho, Por que funciona, Frase de hook, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e transcrição com marcações de tempo.

**Passa para.** DR-03 Do Vídeo Longo aos Shorts.

### DR-03 Do Vídeo Longo aos Shorts

**Para que serve.** Transforma vídeo longo em cortes curtos com hooks.

**Quando usar.** Depois de qualquer vídeo longo.

**O que colar.** O arquivo de Contexto da Marca. Transcrição e lista de cortes.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill DR-03, Do Vídeo Longo aos Shorts.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill transforma vídeo longo em cortes curtos com hooks.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Tabela: Corte, Hook, Texto na tela, Plataforma.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de SV-07 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: transcrição e lista de cortes.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: transforma vídeo longo em cortes curtos com hooks.
4. Preencha a saída: tabela: Corte, Hook, Texto na tela, Plataforma.
5. Rode as três verificações e depois passe o resultado para SV-07.

**Modelo de saída.** Tabela: Corte, Hook, Texto na tela, Plataforma. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais transcrição e lista de cortes para a Forkcast. Saída: tabela: Corte, Hook, Texto na tela, Plataforma, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e transcrição e lista de cortes.

**Passa para.** SV-07 Notas de Edição.

### DR-04 Podcast em Cortes

**Para que serve.** Transforma um episódio de podcast em cortes e posts.

**Quando usar.** Depois de cada episódio.

**O que colar.** O arquivo de Contexto da Marca. Transcrição do episódio.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill DR-04, Podcast em Cortes.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill transforma um episódio de podcast em cortes e posts.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Tabela: Corte, Trecho, Legenda, Plataforma.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de DR-06 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: transcrição do episódio.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: transforma um episódio de podcast em cortes e posts.
4. Preencha a saída: tabela: Corte, Trecho, Legenda, Plataforma.
5. Rode as três verificações e depois passe o resultado para DR-06.

**Modelo de saída.** Tabela: Corte, Trecho, Legenda, Plataforma. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais transcrição do episódio para a Forkcast. Saída: tabela: Corte, Trecho, Legenda, Plataforma, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e transcrição do episódio.

**Passa para.** DR-06 Adaptador de Legendas.

### DR-05 Blog em Carrossel

**Para que serve.** Transforma um artigo em carrossel.

**Quando usar.** Depois de cada artigo.

**O que colar.** O arquivo de Contexto da Marca. O artigo.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill DR-05, Blog em Carrossel.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill transforma um artigo em carrossel.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Tabela: Slide, Título, Linha de texto.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de SO-04 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: o artigo.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: transforma um artigo em carrossel.
4. Preencha a saída: tabela: Slide, Título, Linha de texto.
5. Rode as três verificações e depois passe o resultado para SO-04.

**Modelo de saída.** Tabela: Slide, Título, Linha de texto. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o artigo para a Forkcast. Saída: tabela: Slide, Título, Linha de texto, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e o artigo.

**Passa para.** SO-04 Briefing de Design de Carrossel.

### DR-06 Adaptador de Legendas

**Para que serve.** Reescreve uma legenda para cada plataforma.

**Quando usar.** Antes de publicar em várias plataformas.

**O que colar.** O arquivo de Contexto da Marca. A legenda e a lista de plataformas.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill DR-06, Adaptador de Legendas.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill reescreve uma legenda para cada plataforma.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Tabela: Plataforma, Legenda, Chamada para ação.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de DR-08 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: a legenda e a lista de plataformas.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: reescreve uma legenda para cada plataforma.
4. Preencha a saída: tabela: Plataforma, Legenda, Chamada para ação.
5. Rode as três verificações e depois passe o resultado para DR-08.

**Modelo de saída.** Tabela: Plataforma, Legenda, Chamada para ação. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais a legenda e a lista de plataformas para a Forkcast. Saída: tabela: Plataforma, Legenda, Chamada para ação, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e a legenda e a lista de plataformas.

**Passa para.** DR-08 Checklist de Publicação.

### DR-07 Plano de Publicação Cruzada

**Para que serve.** Planeja quando e onde cada peça é republicada.

**Quando usar.** Semanalmente.

**O que colar.** O arquivo de Contexto da Marca. As peças e os canais desta semana.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill DR-07, Plano de Publicação Cruzada.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill planeja quando e onde cada peça é republicada.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Tabela: Peça, Plataforma, Data, Mudança necessária.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de DR-08 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: as peças e os canais desta semana.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeja quando e onde cada peça é republicada.
4. Preencha a saída: tabela: Peça, Plataforma, Data, Mudança necessária.
5. Rode as três verificações e depois passe o resultado para DR-08.

**Modelo de saída.** Tabela: Peça, Plataforma, Data, Mudança necessária. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais as peças e os canais desta semana para a Forkcast. Saída: tabela: Peça, Plataforma, Data, Mudança necessária, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e as peças e os canais desta semana.

**Passa para.** DR-08 Checklist de Publicação.

### DR-08 Checklist de Publicação

**Para que serve.** Confere se um post está pronto antes de ir ao ar.

**Quando usar.** Antes de cada post.

**O que colar.** O arquivo de Contexto da Marca. O post e a plataforma.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill DR-08, Checklist de Publicação.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill confere se um post está pronto antes de ir ao ar.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Checklist: Formato, Legenda, Tags, Link, Acessibilidade, Aprovação.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de AT-02 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: o post e a plataforma.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: confere se um post está pronto antes de ir ao ar.
4. Preencha a saída: checklist: Formato, Legenda, Tags, Link, Acessibilidade, Aprovação.
5. Rode as três verificações e depois passe o resultado para AT-02.

**Modelo de saída.** Checklist: Formato, Legenda, Tags, Link, Acessibilidade, Aprovação. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o post e a plataforma para a Forkcast. Saída: checklist: Formato, Legenda, Tags, Link, Acessibilidade, Aprovação, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e o post e a plataforma.

**Passa para.** AT-02 Análise de Desempenho de Post.

### DR-09 Conjuntos de Hashtags e Palavras-chave

**Para que serve.** Monta conjuntos de palavras-chave e tags por pilar.

**Quando usar.** Mensalmente.

**O que colar.** O arquivo de Contexto da Marca. Pilares e notas de busca.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill DR-09, Conjuntos de Hashtags e Palavras-chave.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill monta conjuntos de palavras-chave e tags por pilar.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Tabela: Pilar, Palavras-chave, Tags, Plataforma.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de DR-06 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: pilares e notas de busca.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: monta conjuntos de palavras-chave e tags por pilar.
4. Preencha a saída: tabela: Pilar, Palavras-chave, Tags, Plataforma.
5. Rode as três verificações e depois passe o resultado para DR-06.

**Modelo de saída.** Tabela: Pilar, Palavras-chave, Tags, Plataforma. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais pilares e notas de busca para a Forkcast. Saída: tabela: Pilar, Palavras-chave, Tags, Plataforma, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e pilares e notas de busca.

**Passa para.** DR-06 Adaptador de Legendas.

### DR-10 Kit de Advocacy de Colaboradores

**Para que serve.** Dá ao time posts para compartilhar com as próprias palavras.

**Quando usar.** Para lançamentos e peças grandes.

**O que colar.** O arquivo de Contexto da Marca. A peça e os papéis do time.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill DR-10, Kit de Advocacy de Colaboradores.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill dá ao time posts para compartilhar com as próprias palavras.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Kit: Três rascunhos de post, Regras, Links.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de DR-07 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: a peça e os papéis do time.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: dá ao time posts para compartilhar com as próprias palavras.
4. Preencha a saída: kit: Três rascunhos de post, Regras, Links.
5. Rode as três verificações e depois passe o resultado para DR-07.

**Modelo de saída.** Kit: Três rascunhos de post, Regras, Links. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais a peça e os papéis do time para a Forkcast. Saída: kit: Três rascunhos de post, Regras, Links, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e a peça e os papéis do time.

**Passa para.** DR-07 Plano de Publicação Cruzada.

### DR-11 Plano de Troca de Newsletters

**Para que serve.** Planeja trocas com newsletters de tamanho parecido.

**Quando usar.** Trimestralmente.

**O que colar.** O arquivo de Contexto da Marca. Notas sobre o público da sua newsletter.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill DR-11, Plano de Troca de Newsletters.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill planeja trocas com newsletters de tamanho parecido.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Tabela: Tipo de parceiro, Fit, Oferta, Rascunho de mensagem.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de DR-12 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: notas sobre o público da sua newsletter.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeja trocas com newsletters de tamanho parecido.
4. Preencha a saída: tabela: Tipo de parceiro, Fit, Oferta, Rascunho de mensagem.
5. Rode as três verificações e depois passe o resultado para DR-12.

**Modelo de saída.** Tabela: Tipo de parceiro, Fit, Oferta, Rascunho de mensagem. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais notas sobre o público da sua newsletter para a Forkcast. Saída: tabela: Tipo de parceiro, Fit, Oferta, Rascunho de mensagem, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e notas sobre o público da sua newsletter.

**Passa para.** DR-12 Distribuição com Parceiros.

### DR-12 Distribuição com Parceiros

**Para que serve.** Planeja conteúdo compartilhado com marcas parceiras.

**Quando usar.** Quando parceiros compartilham o seu público.

**O que colar.** O arquivo de Contexto da Marca. Lista de parceiros e oferta.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill DR-12, Distribuição com Parceiros.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill planeja conteúdo compartilhado com marcas parceiras.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Tabela: Parceiro, Conteúdo, Canal, Pedido.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de DR-07 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: lista de parceiros e oferta.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeja conteúdo compartilhado com marcas parceiras.
4. Preencha a saída: tabela: Parceiro, Conteúdo, Canal, Pedido.
5. Rode as três verificações e depois passe o resultado para DR-07.

**Modelo de saída.** Tabela: Parceiro, Conteúdo, Canal, Pedido. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais lista de parceiros e oferta para a Forkcast. Saída: tabela: Parceiro, Conteúdo, Canal, Pedido, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e lista de parceiros e oferta.

**Passa para.** DR-07 Plano de Publicação Cruzada.

### DR-13 Seletor de Impulsionamento Pago

**Para que serve.** Escolhe quais posts orgânicos impulsionar com mídia paga.

**Quando usar.** Semanalmente.

**O que colar.** O arquivo de Contexto da Marca. Resultados dos posts e orçamento.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill DR-13, Seletor de Impulsionamento Pago.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill escolhe quais posts orgânicos impulsionar com mídia paga.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Tabela: Post, Por quê, Orçamento, Meta, Regra de parada.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CU-15, AT-10 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: resultados dos posts e orçamento.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escolhe quais posts orgânicos impulsionar com mídia paga.
4. Preencha a saída: tabela: Post, Por quê, Orçamento, Meta, Regra de parada.
5. Rode as três verificações e depois passe o resultado para CU-15, AT-10.

**Modelo de saída.** Tabela: Post, Por quê, Orçamento, Meta, Regra de parada. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais resultados dos posts e orçamento para a Forkcast. Saída: tabela: Post, Por quê, Orçamento, Meta, Regra de parada, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e resultados dos posts e orçamento.

**Passa para.** CU-15 Repasse de Orgânico para Pago, AT-10 Checagem de ROI de Conteúdo.

### DR-14 Reciclador de Evergreen

**Para que serve.** Encontra posts antigos que valem rodar de novo com uma atualização.

**Quando usar.** Mensalmente.

**O que colar.** O arquivo de Contexto da Marca. Arquivo de posts anteriores e resultados.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill DR-14, Reciclador de Evergreen.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill encontra posts antigos que valem rodar de novo com uma atualização.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Tabela: Post, Por que dura, Atualização, Nova data.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de DR-15 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: arquivo de posts anteriores e resultados.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: encontra posts antigos que valem rodar de novo com uma atualização.
4. Preencha a saída: tabela: Post, Por que dura, Atualização, Nova data.
5. Rode as três verificações e depois passe o resultado para DR-15.

**Modelo de saída.** Tabela: Post, Por que dura, Atualização, Nova data. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais arquivo de posts anteriores e resultados para a Forkcast. Saída: tabela: Post, Por que dura, Atualização, Nova data, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e arquivo de posts anteriores e resultados.

**Passa para.** DR-15 Calendário de Reaproveitamento.

### DR-15 Calendário de Reaproveitamento

**Para que serve.** Agenda as peças reaproveitadas ao longo do mês.

**Quando usar.** Semanalmente.

**O que colar.** O arquivo de Contexto da Marca. Peças principais e o plano de publicação cruzada.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill DR-15, Calendário de Reaproveitamento.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill agenda as peças reaproveitadas ao longo do mês.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Tabela: Semana, Peça de origem, Nova peça, Plataforma.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de ED-02 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: peças principais e o plano de publicação cruzada.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: agenda as peças reaproveitadas ao longo do mês.
4. Preencha a saída: tabela: Semana, Peça de origem, Nova peça, Plataforma.
5. Rode as três verificações e depois passe o resultado para ED-02.

**Modelo de saída.** Tabela: Semana, Peça de origem, Nova peça, Plataforma. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais peças principais e o plano de publicação cruzada para a Forkcast. Saída: tabela: Semana, Peça de origem, Nova peça, Plataforma, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e peças principais e o plano de publicação cruzada.

**Passa para.** ED-02 Plano Semanal de Conteúdo.

Quer creators gravando e postando por você em escala, junto com seus anúncios pagos? A UGC Ninja faz distribuição orgânica de UGC para apps, jogos e marcas de consumo. Agende uma conversa pela página de recursos.
