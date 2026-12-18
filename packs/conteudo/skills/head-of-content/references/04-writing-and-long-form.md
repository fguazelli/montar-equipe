## Redação e conteúdo longo

Escreve os artigos, e-mails e páginas que vão mais fundo do que um post.

### WR-01 Redator de Posts de Blog

**Para que serve.** Escreve um post de blog completo a partir de um briefing.

**Quando usar.** Quando um tema pede profundidade.

**O que colar.** O arquivo de Contexto da Marca. O briefing de conteúdo.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill WR-01, Redator de Posts de Blog.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill escreve um
post de blog completo a partir de um briefing.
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
1. Artigo: Título, Introdução, Seções, Conclusão, Chamada para ação.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre WR-14 e WR-15 rodar em
   seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: o briefing de conteúdo.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve um post de blog completo a partir de um briefing.
4. Preencha a saída: artigo: Título, Introdução, Seções, Conclusão, Chamada para ação.
5. Faça as três verificações e passe o resultado para WR-14, WR-15.

**Modelo de saída.** Artigo: Título, Introdução, Seções, Conclusão, Chamada para ação. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o briefing de conteúdo da Forkcast. Saída: artigo: Título, Introdução, Seções, Conclusão, Chamada para ação, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e o briefing de conteúdo.

**Passa para.** WR-14 Editor de Linha, WR-15 Checagem de Fatos.

### WR-02 Briefing de Artigo de SEO

**Para que serve.** Escreve um briefing guiado pela busca, com as perguntas a responder.

**Quando usar.** Antes de qualquer artigo para buscadores.

**O que colar.** O arquivo de Contexto da Marca. A pergunta-alvo e o público.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill WR-02, Briefing de Artigo de SEO.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill escreve um
briefing guiado pela busca, com as perguntas a responder.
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
1. Briefing: Pergunta, Intenção de busca, Estrutura, Pontos a cobrir,
   Links internos.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre WR-01 rodar em seguida,
   e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: a pergunta-alvo e o público.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve um briefing guiado pela busca, com as perguntas a responder.
4. Preencha a saída: briefing: Pergunta, Intenção de busca, Estrutura, Pontos a cobrir, Links internos.
5. Faça as três verificações e passe o resultado para WR-01.

**Modelo de saída.** Briefing: Pergunta, Intenção de busca, Estrutura, Pontos a cobrir, Links internos. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais a pergunta-alvo e o público da Forkcast. Saída: briefing: Pergunta, Intenção de busca, Estrutura, Pontos a cobrir, Links internos, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e a pergunta-alvo e o público.

**Passa para.** WR-01 Redator de Posts de Blog.

### WR-03 Redator de Newsletter

**Para que serve.** Escreve uma edição de newsletter na voz da marca.

**Quando usar.** Toda semana ou todo mês.

**O que colar.** O arquivo de Contexto da Marca. Os posts e as novidades do período.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill WR-03, Redator de Newsletter.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill escreve
uma edição de newsletter na voz da marca.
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
1. Edição: Assunto do e-mail, Abertura, Três seções, Chamada para
   ação.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre WR-12 e DR-11 rodar em
   seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: os posts e as novidades do período.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve uma edição de newsletter na voz da marca.
4. Preencha a saída: edição: Assunto do e-mail, Abertura, Três seções, Chamada para ação.
5. Faça as três verificações e passe o resultado para WR-12, DR-11.

**Modelo de saída.** Edição: Assunto do e-mail, Abertura, Três seções, Chamada para ação. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os posts e as novidades do período da Forkcast. Saída: edição: Assunto do e-mail, Abertura, Três seções, Chamada para ação, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e os posts e as novidades do período.

**Passa para.** WR-12 Variações de Título, DR-11 Plano de Troca de Newsletters.

### WR-04 Redator de Sequência de E-mails

**Para que serve.** Escreve uma sequência curta de e-mails para um único objetivo.

**Quando usar.** Para onboarding, lançamentos ou reconquista de clientes.

**O que colar.** O arquivo de Contexto da Marca. Objetivo, público e oferta.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill WR-04, Redator de Sequência de
E-mails.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill escreve
uma sequência curta de e-mails para um único objetivo.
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
1. Tabela: E-mail, Dia de envio, Assunto, Corpo, Chamada para ação.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre WR-12 rodar em seguida,
   e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: objetivo, público e oferta.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve uma sequência curta de e-mails para um único objetivo.
4. Preencha a saída: tabela: E-mail, Dia de envio, Assunto, Corpo, Chamada para ação.
5. Faça as três verificações e passe o resultado para WR-12.

**Modelo de saída.** Tabela: E-mail, Dia de envio, Assunto, Corpo, Chamada para ação. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais objetivo, público e oferta da Forkcast. Saída: tabela: E-mail, Dia de envio, Assunto, Corpo, Chamada para ação, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e objetivo, público e oferta.

**Passa para.** WR-12 Variações de Título.

### WR-05 Copy de Landing Page

**Para que serve.** Escreve o texto de uma landing page.

**Quando usar.** Antes de uma campanha ou lançamento.

**O que colar.** O arquivo de Contexto da Marca. Oferta, público e as provas que você tem.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill WR-05, Copy de Landing Page.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill escreve o
texto de uma landing page.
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
1. Seções: Título, Subtítulo, Benefícios, Prova, Perguntas, Chamada
   para ação.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre BV-10 rodar em seguida,
   e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: oferta, público e as provas que você tem.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve o texto de uma landing page.
4. Preencha a saída: seções: Título, Subtítulo, Benefícios, Prova, Perguntas, Chamada para ação.
5. Faça as três verificações e passe o resultado para BV-10.

**Modelo de saída.** Seções: Título, Subtítulo, Benefícios, Prova, Perguntas, Chamada para ação. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais oferta, público e as provas que você tem da Forkcast. Saída: seções: Título, Subtítulo, Benefícios, Prova, Perguntas, Chamada para ação, preenchidas para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e oferta, público e as provas que você tem.

**Passa para.** BV-10 Verificador de Alegações.

### WR-06 Modelo de História de Cliente

**Para que serve.** Monta um modelo para as histórias reais de clientes que você coleta.

**Quando usar.** Quando clientes compartilham resultados.

**O que colar.** O arquivo de Contexto da Marca. Uma entrevista ou anotação de cliente que você tenha.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill WR-06, Modelo de História de
Cliente.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill monta um
modelo para as histórias reais de clientes que você coleta.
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
1. Modelo: Antes, Virada, Depois, Citação, Checagem de permissão.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre SO-03 e BV-11 rodar em
   seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: uma entrevista ou anotação de cliente que você tenha.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: monta um modelo para as histórias reais de clientes que você coleta.
4. Preencha a saída: modelo: Antes, Virada, Depois, Citação, Checagem de permissão.
5. Faça as três verificações e passe o resultado para SO-03, BV-11.

**Modelo de saída.** Modelo: Antes, Virada, Depois, Citação, Checagem de permissão. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais uma entrevista ou anotação de cliente que você tenha da Forkcast. Saída: modelo: Antes, Virada, Depois, Citação, Checagem de permissão, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e uma entrevista ou anotação de cliente que você tenha.

**Passa para.** SO-03 Carrosséis no Instagram, BV-11 Banco de Provas.

### WR-07 Redator de Guias

**Para que serve.** Escreve um guia passo a passo sobre uma tarefa.

**Quando usar.** Quando clientes fazem sempre a mesma pergunta de "como fazer".

**O que colar.** O arquivo de Contexto da Marca. A tarefa e os passos que você conhece.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill WR-07, Redator de Guias.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill escreve um
guia passo a passo sobre uma tarefa.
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
1. Guia: Título, Para quem é, Passos, Erros comuns, Próximo passo.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre DR-05 rodar em seguida,
   e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: a tarefa e os passos que você conhece.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve um guia passo a passo sobre uma tarefa.
4. Preencha a saída: guia: Título, Para quem é, Passos, Erros comuns, Próximo passo.
5. Faça as três verificações e passe o resultado para DR-05.

**Modelo de saída.** Guia: Título, Para quem é, Passos, Erros comuns, Próximo passo. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais a tarefa e os passos que você conhece da Forkcast. Saída: guia: Título, Para quem é, Passos, Erros comuns, Próximo passo, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e a tarefa e os passos que você conhece.

**Passa para.** DR-05 Blog em Carrossel.

### WR-08 Redator de Listas

**Para que serve.** Escreve um artigo em formato de lista numerada.

**Quando usar.** Para temas simples de busca ou de redes sociais.

**O que colar.** O arquivo de Contexto da Marca. O tema e os pontos a incluir.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill WR-08, Redator de Listas.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill escreve um
artigo em formato de lista numerada.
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
1. Artigo com pontos numerados e uma linha para cada um.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre DR-05 rodar em seguida,
   e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: o tema e os pontos a incluir.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve um artigo em formato de lista numerada.
4. Preencha a saída: artigo com pontos numerados e uma linha para cada um.
5. Faça as três verificações e passe o resultado para DR-05.

**Modelo de saída.** Artigo com pontos numerados e uma linha para cada um. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o tema e os pontos a incluir da Forkcast. Saída: artigo com pontos numerados e uma linha para cada um, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e o tema e os pontos a incluir.

**Passa para.** DR-05 Blog em Carrossel.

### WR-09 Artigo de Opinião

**Para que serve.** Escreve um texto de ponto de vista claro para o fundador.

**Quando usar.** Quando o fundador tem uma opinião forte.

**O que colar.** O arquivo de Contexto da Marca. A opinião e as razões por trás dela.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill WR-09, Artigo de Opinião.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill escreve um
texto de ponto de vista claro para o fundador.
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
1. Artigo: Tese, Três razões, Objeção, Fechamento.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre SO-01 rodar em seguida,
   e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: a opinião e as razões por trás dela.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve um texto de ponto de vista claro para o fundador.
4. Preencha a saída: artigo: Tese, Três razões, Objeção, Fechamento.
5. Faça as três verificações e passe o resultado para SO-01.

**Modelo de saída.** Artigo: Tese, Três razões, Objeção, Fechamento. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais a opinião e as razões por trás dela da Forkcast. Saída: artigo: Tese, Três razões, Objeção, Fechamento, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e a opinião e as razões por trás dela.

**Passa para.** SO-01 Posts do Fundador no LinkedIn.

### WR-10 Copy de Página de Produto

**Para que serve.** Escreve textos de produto ou no estilo de loja de aplicativos.

**Quando usar.** Quando uma página de produto precisa de textos novos.

**O que colar.** O arquivo de Contexto da Marca. Fatos do produto e funcionalidades.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill WR-10, Copy de Página de Produto.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill escreve
textos de produto ou no estilo de loja de aplicativos.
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
1. Seções: Título, O que faz, Funcionalidades, Para quem é.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre BV-10 rodar em seguida,
   e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: fatos do produto e funcionalidades.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve textos de produto ou no estilo de loja de aplicativos.
4. Preencha a saída: seções: Título, O que faz, Funcionalidades, Para quem é.
5. Faça as três verificações e passe o resultado para BV-10.

**Modelo de saída.** Seções: Título, O que faz, Funcionalidades, Para quem é. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais fatos do produto e funcionalidades da Forkcast. Saída: seções: Título, O que faz, Funcionalidades, Para quem é, preenchidas para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e fatos do produto e funcionalidades.

**Passa para.** BV-10 Verificador de Alegações.

### WR-11 Página de FAQ

**Para que serve.** Escreve respostas claras para as perguntas mais comuns dos clientes.

**Quando usar.** Quando o suporte recebe perguntas repetidas.

**O que colar.** O arquivo de Contexto da Marca. Perguntas do suporte e dos comentários.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill WR-11, Página de FAQ.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill escreve
respostas claras para as perguntas mais comuns dos clientes.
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
1. Tabela: Pergunta, Resposta, Link.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre CE-04 rodar em seguida,
   e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: perguntas do suporte e dos comentários.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve respostas claras para as perguntas mais comuns dos clientes.
4. Preencha a saída: tabela: Pergunta, Resposta, Link.
5. Faça as três verificações e passe o resultado para CE-04.

**Modelo de saída.** Tabela: Pergunta, Resposta, Link. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais perguntas do suporte e dos comentários da Forkcast. Saída: tabela: Pergunta, Resposta, Link, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e perguntas do suporte e dos comentários.

**Passa para.** CE-04 Ideias de Conteúdo a Partir de FAQ.

### WR-12 Variações de Título

**Para que serve.** Escreve dez opções de título para um conteúdo.

**Quando usar.** Antes de publicar qualquer texto.

**O que colar.** O arquivo de Contexto da Marca. O rascunho do texto.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill WR-12, Variações de Título.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill escreve
dez opções de título para um conteúdo.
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
1. Dez títulos agrupados por ângulo, com a melhor escolha.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre WR-13 rodar em seguida,
   e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: o rascunho do texto.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve dez opções de título para um conteúdo.
4. Preencha a saída: dez títulos agrupados por ângulo, com a melhor escolha.
5. Faça as três verificações e passe o resultado para WR-13.

**Modelo de saída.** Dez títulos agrupados por ângulo, com a melhor escolha. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o rascunho do texto da Forkcast. Saída: dez títulos agrupados por ângulo, com a melhor escolha, preenchidos para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e o rascunho do texto.

**Passa para.** WR-13 Reescritor de Introdução.

### WR-13 Reescritor de Introdução

**Para que serve.** Reescreve as primeiras linhas para o leitor continuar lendo.

**Quando usar.** Quando a abertura parece lenta.

**O que colar.** O arquivo de Contexto da Marca. O rascunho da introdução.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill WR-13, Reescritor de Introdução.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill reescreve
as primeiras linhas para o leitor continuar lendo.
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
1. Três introduções reescritas e por que cada uma funciona.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre WR-14 rodar em seguida,
   e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: o rascunho da introdução.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: reescreve as primeiras linhas para o leitor continuar lendo.
4. Preencha a saída: três introduções reescritas e por que cada uma funciona.
5. Faça as três verificações e passe o resultado para WR-14.

**Modelo de saída.** Três introduções reescritas e por que cada uma funciona. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o rascunho da introdução da Forkcast. Saída: três introduções reescritas e por que cada uma funciona, preenchidas para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e o rascunho da introdução.

**Passa para.** WR-14 Editor de Linha.

### WR-14 Editor de Linha

**Para que serve.** Enxuga um rascunho linha por linha sem mudar o sentido.

**Quando usar.** Antes de qualquer texto ir ao ar.

**O que colar.** O arquivo de Contexto da Marca. O rascunho.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill WR-14, Editor de Linha.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill enxuga um
rascunho linha por linha sem mudar o sentido.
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
1. Rascunho editado e uma lista das mudanças.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre WR-15 rodar em seguida,
   e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: o rascunho.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: enxuga um rascunho linha por linha sem mudar o sentido.
4. Preencha a saída: rascunho editado e uma lista das mudanças.
5. Faça as três verificações e passe o resultado para WR-15.

**Modelo de saída.** Rascunho editado e uma lista das mudanças. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o rascunho da Forkcast. Saída: rascunho editado e uma lista das mudanças, preenchidos para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e o rascunho.

**Passa para.** WR-15 Checagem de Fatos.

### WR-15 Checagem de Fatos

**Para que serve.** Lista cada afirmação de um rascunho e a prova de que cada uma precisa.

**Quando usar.** Antes de publicar.

**O que colar.** O arquivo de Contexto da Marca. O rascunho e suas fontes.

**O prompt do Claude.**

```txt
Você é meu Head de Conteúdo. Skill WR-15, Checagem de Fatos.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill lista cada
afirmação de um rascunho e a prova de que cada uma precisa.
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
1. Tabela: Afirmação, Fonte, Situação, Correção.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título Decisão humana: o que só eu decido.
4. Uma linha com o título Próximo: qual entre BV-10 rodar em seguida,
   e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: o rascunho e suas fontes.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: lista cada afirmação de um rascunho e a prova de que cada uma precisa.
4. Preencha a saída: tabela: Afirmação, Fonte, Situação, Correção.
5. Faça as três verificações e passe o resultado para BV-10.

**Modelo de saída.** Tabela: Afirmação, Fonte, Situação, Correção. Depois Faltando, Decisão humana e Próximo.

**Exemplo prático (Marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o rascunho e suas fontes da Forkcast. Saída: tabela: Afirmação, Fonte, Situação, Correção, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha ainda não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e o rascunho e suas fontes.

**Passa para.** BV-10 Verificador de Alegações.

