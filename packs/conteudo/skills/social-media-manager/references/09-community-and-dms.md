## Comunidade e DMs

Redige respostas a comentários e mensagens e ajuda a construir uma audiência fiel.

### CM-01 Banco de Respostas a Comentários

**Para que serve.** Escreve respostas para os tipos de comentário mais comuns.

**Quando usar.** Antes de uma semana movimentada.

**O que colar.** O arquivo de Contexto da Marca. Comentários recentes.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill CM-01, Banco de Respostas a Comentários.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill escreve
respostas para os tipos de comentário mais comuns.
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
1. Tabela: Tipo de comentário, Opções de resposta, Escalar se.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (CM-14) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: comentários recentes.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escrever respostas para os tipos de comentário mais comuns.
4. Preencha a saída: tabela: Tipo de comentário, Opções de resposta, Escalar se.
5. Rode as três verificações e passe o resultado para a CM-14.

**Modelo de saída.** Tabela: Tipo de comentário, Opções de resposta, Escalar se. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os comentários recentes da Forkcast. Saída: tabela: Tipo de comentário, Opções de resposta, Escalar se, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e os comentários recentes.

**Passa para.** CM-14 Rotina Diária de Engajamento.

### CM-02 Modelos de Resposta a DMs

**Para que serve.** Redige respostas para as mensagens mais comuns.

**Quando usar.** Toda semana.

**O que colar.** O arquivo de Contexto da Marca. Tipos comuns de DM.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill CM-02, Modelos de Resposta a DMs.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill redige
respostas para as mensagens mais comuns.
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
1. Tabela: Tipo de DM, Resposta, Próximo passo.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (CM-14) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: tipos comuns de DM.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: redigir respostas para as mensagens mais comuns.
4. Preencha a saída: tabela: Tipo de DM, Resposta, Próximo passo.
5. Rode as três verificações e passe o resultado para a CM-14.

**Modelo de saída.** Tabela: Tipo de DM, Resposta, Próximo passo. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os tipos comuns de DM da Forkcast. Saída: tabela: Tipo de DM, Resposta, Próximo passo, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e os tipos comuns de DM.

**Passa para.** CM-14 Rotina Diária de Engajamento.

### CM-03 Respostas a Perguntas Frequentes

**Para que serve.** Escreve respostas para as perguntas que mais aparecem.

**Quando usar.** Todo mês.

**O que colar.** O arquivo de Contexto da Marca. Perguntas vindas de comentários e DMs.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill CM-03, Respostas a Perguntas Frequentes.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill escreve
respostas para as perguntas que mais aparecem.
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
1. Tabela: Pergunta, Resposta.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (CM-01) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: perguntas vindas de comentários e DMs.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escrever respostas para as perguntas que mais aparecem.
4. Preencha a saída: tabela: Pergunta, Resposta.
5. Rode as três verificações e passe o resultado para a CM-01.

**Modelo de saída.** Tabela: Pergunta, Resposta. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais as perguntas vindas de comentários e DMs da Forkcast. Saída: tabela: Pergunta, Resposta, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e as perguntas vindas de comentários e DMs.

**Passa para.** CM-01 Banco de Respostas a Comentários.

### CM-04 Respostas a Comentários Negativos

**Para que serve.** Redige respostas calmas a críticas.

**Quando usar.** Quando aparecerem comentários negativos.

**O que colar.** O arquivo de Contexto da Marca. O comentário e os fatos.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill CM-04, Respostas a Comentários
Negativos.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill redige
respostas calmas a críticas.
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
1. Rascunho da resposta, nota de tom, escalar sim ou não.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (CM-05) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: o comentário e os fatos.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: redigir respostas calmas a críticas.
4. Preencha a saída: rascunho da resposta, nota de tom, escalar sim ou não.
5. Rode as três verificações e passe o resultado para a CM-05.

**Modelo de saída.** Rascunho da resposta, nota de tom, escalar sim ou não. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o comentário e os fatos da Forkcast. Saída: rascunho da resposta, nota de tom, escalar sim ou não, preenchidos para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca, o comentário e os fatos.

**Passa para.** CM-05 Plano de Resposta a Crises.

### CM-05 Plano de Resposta a Crises

**Para que serve.** Planeja as respostas quando algo dá errado em público.

**Quando usar.** Antes de uma crise e, depois, no dia.

**O que colar.** O arquivo de Contexto da Marca. O problema e os fatos.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill CM-05, Plano de Resposta a Crises.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill planeja as
respostas quando algo dá errado em público.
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
1. Plano: Mensagem provisória, Quem aprova, Canais, Atualizações.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (SS-14) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: o problema e os fatos.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planejar as respostas quando algo dá errado em público.
4. Preencha a saída: plano: Mensagem provisória, Quem aprova, Canais, Atualizações.
5. Rode as três verificações e passe o resultado para a SS-14.

**Modelo de saída.** Plano: Mensagem provisória, Quem aprova, Canais, Atualizações. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o problema e os fatos da Forkcast. Saída: plano: Mensagem provisória, Quem aprova, Canais, Atualizações, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca, o problema e os fatos.

**Passa para.** SS-14 Política de Redes Sociais.

### CM-06 Provocações para a Comunidade

**Para que serve.** Escreve perguntas que convidam as pessoas a responder.

**Quando usar.** Toda semana.

**O que colar.** O arquivo de Contexto da Marca. Pilares.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill CM-06, Provocações para a Comunidade.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill escreve
perguntas que convidam as pessoas a responder.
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
1. Dez provocações.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (CM-15) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: pilares.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escrever perguntas que convidam as pessoas a responder.
4. Preencha a saída: dez provocações.
5. Rode as três verificações e passe o resultado para a CM-15.

**Modelo de saída.** Dez provocações. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os pilares da Forkcast. Saída: dez provocações, preenchidas para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e os pilares.

**Passa para.** CM-15 Relatório da Comunidade.

### CM-07 Programa de Superfãs

**Para que serve.** Planeja como recompensar e dar destaque aos melhores fãs.

**Quando usar.** Quando surgirem fãs assíduos.

**O que colar.** O arquivo de Contexto da Marca. Anotações sobre os fãs.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill CM-07, Programa de Superfãs.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill planeja
como recompensar e dar destaque aos melhores fãs.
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
1. Plano: Quem se qualifica, Recompensas, Permissão.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (CM-09) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: anotações sobre os fãs.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planejar como recompensar e dar destaque aos melhores fãs.
4. Preencha a saída: plano: Quem se qualifica, Recompensas, Permissão.
5. Rode as três verificações e passe o resultado para a CM-09.

**Modelo de saída.** Plano: Quem se qualifica, Recompensas, Permissão. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais as anotações sobre os fãs da Forkcast. Saída: plano: Quem se qualifica, Recompensas, Permissão, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e as anotações sobre os fãs.

**Passa para.** CM-09 Repostagem de Conteúdo de Clientes.

### CM-08 Escuta Social

**Para que serve.** Agrupa o que as pessoas dizem sobre a marca.

**Quando usar.** Toda semana.

**O que colar.** O arquivo de Contexto da Marca. Menções e comentários que você coletou.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill CM-08, Escuta Social.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill agrupa o
que as pessoas dizem sobre a marca.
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
1. Tabela: Tema, Sentimento, Exemplo, Ação.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (CM-15) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: menções e comentários que você coletou.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: agrupar o que as pessoas dizem sobre a marca.
4. Preencha a saída: tabela: Tema, Sentimento, Exemplo, Ação.
5. Rode as três verificações e passe o resultado para a CM-15.

**Modelo de saída.** Tabela: Tema, Sentimento, Exemplo, Ação. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais as menções e comentários coletados sobre a Forkcast. Saída: tabela: Tema, Sentimento, Exemplo, Ação, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e as menções e comentários que você coletou.

**Passa para.** CM-15 Relatório da Comunidade.

### CM-09 Repostagem de Conteúdo de Clientes

**Para que serve.** Define regras para repostar publicações de clientes.

**Quando usar.** Quando clientes marcarem a marca.

**O que colar.** O arquivo de Contexto da Marca. Publicações marcadas e permissões.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill CM-09, Repostagem de Conteúdo de
Clientes.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill define
regras para repostar publicações de clientes.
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
1. Checklist: Permissão, Crédito, Rascunho da mensagem.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (CL-12) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: publicações marcadas e permissões.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: definir regras para repostar publicações de clientes.
4. Preencha a saída: checklist: Permissão, Crédito, Rascunho da mensagem.
5. Rode as três verificações e passe o resultado para a CL-12.

**Modelo de saída.** Checklist: Permissão, Crédito, Rascunho da mensagem. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais as publicações marcadas e permissões da Forkcast. Saída: checklist: Permissão, Crédito, Rascunho da mensagem, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e as publicações marcadas e permissões.

**Passa para.** CL-12 Plano de Reaproveitamento.

### CM-10 Respostas a Avaliações

**Para que serve.** Redige respostas a avaliações.

**Quando usar.** Toda semana.

**O que colar.** O arquivo de Contexto da Marca. Avaliações novas.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill CM-10, Respostas a Avaliações.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill redige
respostas a avaliações.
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
1. Tabela: Avaliação, Resposta.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (CM-15) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: avaliações novas.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: redigir respostas a avaliações.
4. Preencha a saída: tabela: Avaliação, Resposta.
5. Rode as três verificações e passe o resultado para a CM-15.

**Modelo de saída.** Tabela: Avaliação, Resposta. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais as avaliações novas da Forkcast. Saída: tabela: Avaliação, Resposta, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e as avaliações novas.

**Passa para.** CM-15 Relatório da Comunidade.

### CM-11 Diretrizes da Comunidade

**Para que serve.** Escreve as regras para comentários e grupos.

**Quando usar.** Antes de abrir uma comunidade.

**O que colar.** O arquivo de Contexto da Marca. Valores e riscos.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill CM-11, Diretrizes da Comunidade.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill escreve as
regras para comentários e grupos.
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
1. Diretrizes: Pode, Não pode, O que acontece.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (CM-12) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: valores e riscos.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escrever as regras para comentários e grupos.
4. Preencha a saída: diretrizes: Pode, Não pode, O que acontece.
5. Rode as três verificações e passe o resultado para a CM-12.

**Modelo de saída.** Diretrizes: Pode, Não pode, O que acontece. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os valores e riscos da Forkcast. Saída: diretrizes: Pode, Não pode, O que acontece, preenchidas para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e os valores e riscos.

**Passa para.** CM-12 Regras de Moderação.

### CM-12 Regras de Moderação

**Para que serve.** Define o que ocultar, apagar, responder ou escalar.

**Quando usar.** Antes de períodos movimentados.

**O que colar.** O arquivo de Contexto da Marca. Diretrizes e problemas anteriores.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill CM-12, Regras de Moderação.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill define o
que ocultar, apagar, responder ou escalar.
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
1. Tabela: Tipo de comentário, Ação, Responsável.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (CM-14) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: diretrizes e problemas anteriores.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: definir o que ocultar, apagar, responder ou escalar.
4. Preencha a saída: tabela: Tipo de comentário, Ação, Responsável.
5. Rode as três verificações e passe o resultado para a CM-14.

**Modelo de saída.** Tabela: Tipo de comentário, Ação, Responsável. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais as diretrizes e problemas anteriores da Forkcast. Saída: tabela: Tipo de comentário, Ação, Responsável, preenchida para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e as diretrizes e problemas anteriores.

**Passa para.** CM-14 Rotina Diária de Engajamento.

### CM-13 Plano de Resposta dos Creators

**Para que serve.** Planeja como os creators respondem aos comentários das próprias publicações.

**Quando usar.** A cada publicação de creator.

**O que colar.** O arquivo de Contexto da Marca. Briefing e perguntas comuns.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill CM-13, Plano de Resposta dos Creators.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill planeja
como os creators respondem aos comentários das próprias publicações.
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
1. Guia de respostas para o creator.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (CR-05) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: briefing e perguntas comuns.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planejar como os creators respondem aos comentários das próprias publicações.
4. Preencha a saída: guia de respostas para o creator.
5. Rode as três verificações e passe o resultado para a CR-05.

**Modelo de saída.** Guia de respostas para o creator. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o briefing e as perguntas comuns da Forkcast. Saída: guia de respostas para o creator, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e o briefing e as perguntas comuns.

**Passa para.** CR-05 Briefing de Creator.

### CM-14 Rotina Diária de Engajamento

**Para que serve.** Define um bloco diário de 15 minutos para respostas e comentários.

**Quando usar.** Todo dia.

**O que colar.** O arquivo de Contexto da Marca. Plataformas e banco de respostas.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill CM-14, Rotina Diária de Engajamento.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill define um
bloco diário de 15 minutos para respostas e comentários.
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
1. Checklist minuto a minuto: Responder, Comentar, Registrar.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (CM-15) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: plataformas e banco de respostas.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: definir um bloco diário de 15 minutos para respostas e comentários.
4. Preencha a saída: checklist minuto a minuto: Responder, Comentar, Registrar.
5. Rode as três verificações e passe o resultado para a CM-15.

**Modelo de saída.** Checklist minuto a minuto: Responder, Comentar, Registrar. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais as plataformas e o banco de respostas da Forkcast. Saída: checklist minuto a minuto: Responder, Comentar, Registrar, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e as plataformas e o banco de respostas.

**Passa para.** CM-15 Relatório da Comunidade.

### CM-15 Relatório da Comunidade

**Para que serve.** Resume a saúde da comunidade a cada mês.

**Quando usar.** Todo mês.

**O que colar.** O arquivo de Contexto da Marca. Resumo de comentários, DMs e avaliações.

**O prompt para o Claude.**

```txt
Você é meu Social Media Manager. Skill CM-15, Relatório da Comunidade.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill resume a
saúde da comunidade a cada mês.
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
1. Relatório: Temas, Conquistas, Problemas, Ações.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próxima: qual skill (AR-10) rodar em seguida e por quê.

Cole os seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto da Marca e os dados: resumo de comentários, DMs e avaliações.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: resumir a saúde da comunidade a cada mês.
4. Preencha a saída: relatório: Temas, Conquistas, Problemas, Ações.
5. Rode as três verificações e passe o resultado para a AR-10.

**Modelo de saída.** Relatório: Temas, Conquistas, Problemas, Ações. Depois, Faltando, A pessoa decide e Próxima.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o resumo de comentários, DMs e avaliações da Forkcast. Saída: relatório: Temas, Conquistas, Problemas, Ações, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus dados, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto da Marca e o resumo de comentários, DMs e avaliações.

**Passa para.** AR-10 Revisão Mensal de Redes Sociais.

