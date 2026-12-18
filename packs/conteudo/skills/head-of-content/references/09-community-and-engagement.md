## Comunidade e Engajamento

Transforma comentários, DMs e fãs em conversa e conteúdo.

### CE-01 Banco de Respostas a Comentários

**Para que serve.** Escreve respostas para os tipos de comentário mais comuns.

**Quando usar.** Antes de uma semana de muitas publicações.

**O que colar.** O arquivo de Contexto de Marca. Comentários recentes.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill CE-01, Banco de Respostas a Comentários.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill escreve respostas para os tipos de comentário mais comuns.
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
1. Tabela: Tipo de comentário, Opções de resposta, Escalar se.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CE-05 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: comentários recentes.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve respostas para os tipos de comentário mais comuns.
4. Preencha a saída: tabela: Tipo de comentário, Opções de resposta, Escalar se.
5. Rode as três verificações e passe o resultado para CE-05.

**Modelo de saída.** Tabela: Tipo de comentário, Opções de resposta, Escalar se. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais comentários recentes da Forkcast. Saída: tabela: Tipo de comentário, Opções de resposta, Escalar se, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e comentários recentes.

**Passa o bastão para.** CE-05 Respostas a Comentários Negativos.

### CE-02 Ideias de Vídeo-Resposta

**Para que serve.** Transforma comentários em vídeos de resposta.

**Quando usar.** Semanalmente.

**O que colar.** O arquivo de Contexto de Marca. Principais comentários e perguntas.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill CE-02, Ideias de Vídeo-Resposta.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill transforma comentários em vídeos de resposta.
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
1. Tabela: Comentário, Ideia de vídeo, Hook.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de SV-03 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: principais comentários e perguntas.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: transforma comentários em vídeos de resposta.
4. Preencha a saída: tabela: Comentário, Ideia de vídeo, Hook.
5. Rode as três verificações e passe o resultado para SV-03.

**Modelo de saída.** Tabela: Comentário, Ideia de vídeo, Hook. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais principais comentários e perguntas da Forkcast. Saída: tabela: Comentário, Ideia de vídeo, Hook, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e principais comentários e perguntas.

**Passa o bastão para.** SV-03 Redator de Roteiro Curto.

### CE-03 Provocações para a Comunidade

**Para que serve.** Escreve perguntas que convidam a responder.

**Quando usar.** Semanalmente.

**O que colar.** O arquivo de Contexto de Marca. Pilares e temas do momento.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill CE-03, Provocações para a Comunidade.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill escreve perguntas que convidam a responder.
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
1. Dez provocações, cada uma com um formato.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CE-15 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: pilares e temas do momento.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve perguntas que convidam a responder.
4. Preencha a saída: dez provocações, cada uma com um formato.
5. Rode as três verificações e passe o resultado para CE-15.

**Modelo de saída.** Dez provocações, cada uma com um formato. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais pilares e temas do momento da Forkcast. Saída: dez provocações, cada uma com um formato, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e pilares e temas do momento.

**Passa o bastão para.** CE-15 Relatório da Comunidade.

### CE-04 Ideias de Conteúdo a Partir de FAQ

**Para que serve.** Transforma perguntas frequentes em conteúdo.

**Quando usar.** Mensalmente.

**O que colar.** O arquivo de Contexto de Marca. Perguntas do suporte e dos comentários.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill CE-04, Ideias de Conteúdo a Partir de FAQ.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill transforma perguntas frequentes em conteúdo.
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
1. Tabela: Pergunta, Ideia de conteúdo, Formato.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de WR-11 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: perguntas do suporte e dos comentários.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: transforma perguntas frequentes em conteúdo.
4. Preencha a saída: tabela: Pergunta, Ideia de conteúdo, Formato.
5. Rode as três verificações e passe o resultado para WR-11.

**Modelo de saída.** Tabela: Pergunta, Ideia de conteúdo, Formato. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais perguntas do suporte e dos comentários da Forkcast. Saída: tabela: Pergunta, Ideia de conteúdo, Formato, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e perguntas do suporte e dos comentários.

**Passa o bastão para.** WR-11 Página de FAQ.

### CE-05 Respostas a Comentários Negativos

**Para que serve.** Redige respostas calmas a críticas.

**Quando usar.** Quando aparecerem comentários negativos.

**O que colar.** O arquivo de Contexto de Marca. O comentário e os fatos.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill CE-05, Respostas a Comentários Negativos.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill redige respostas calmas a críticas.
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
1. Rascunho de resposta, nota de tom, escalar sim ou não.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CE-13 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: o comentário e os fatos.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: redige respostas calmas a críticas.
4. Preencha a saída: rascunho de resposta, nota de tom, escalar sim ou não.
5. Rode as três verificações e passe o resultado para CE-13.

**Modelo de saída.** Rascunho de resposta, nota de tom, escalar sim ou não. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais o comentário e os fatos da Forkcast. Saída: rascunho de resposta, nota de tom, escalar sim ou não, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e o comentário e os fatos.

**Passa o bastão para.** CE-13 Plano de Resposta a Crises.

### CE-06 Respostas a DMs

**Para que serve.** Redige respostas para as mensagens diretas mais comuns.

**Quando usar.** Semanalmente.

**O que colar.** O arquivo de Contexto de Marca. Tipos comuns de DM.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill CE-06, Respostas a DMs.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill redige respostas para as mensagens diretas mais comuns.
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
1. Tabela: Tipo de DM, Resposta, Próximo passo.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CE-01 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: tipos comuns de DM.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: redige respostas para as mensagens diretas mais comuns.
4. Preencha a saída: tabela: Tipo de DM, Resposta, Próximo passo.
5. Rode as três verificações e passe o resultado para CE-01.

**Modelo de saída.** Tabela: Tipo de DM, Resposta, Próximo passo. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais tipos comuns de DM da Forkcast. Saída: tabela: Tipo de DM, Resposta, Próximo passo, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e tipos comuns de DM.

**Passa o bastão para.** CE-01 Banco de Respostas a Comentários.

### CE-07 Programa de Superfãs

**Para que serve.** Planeja como recompensar e destacar os melhores fãs.

**Quando usar.** Quando surgirem fãs recorrentes.

**O que colar.** O arquivo de Contexto de Marca. Anotações da lista de fãs.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill CE-07, Programa de Superfãs.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill planeja como recompensar e destacar os melhores fãs.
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
1. Plano: Quem se qualifica, Recompensas, Uso do conteúdo, Permissão.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CE-09 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: anotações da lista de fãs.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeja como recompensar e destacar os melhores fãs.
4. Preencha a saída: plano: Quem se qualifica, Recompensas, Uso do conteúdo, Permissão.
5. Rode as três verificações e passe o resultado para CE-09.

**Modelo de saída.** Plano: Quem se qualifica, Recompensas, Uso do conteúdo, Permissão. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais anotações da lista de fãs da Forkcast. Saída: plano: Quem se qualifica, Recompensas, Uso do conteúdo, Permissão, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e anotações da lista de fãs.

**Passa o bastão para.** CE-09 Repostagem de Conteúdo de Clientes.

### CE-08 Escuta Social

**Para que serve.** Agrupa o que as pessoas dizem sobre a marca e o tema.

**Quando usar.** Semanalmente.

**O que colar.** O arquivo de Contexto de Marca. Menções e comentários que você coletou.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill CE-08, Escuta Social.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill agrupa o que as pessoas dizem sobre a marca e o tema.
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
1. Tabela: Tema, Sentimento, Exemplo, Ação.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CE-15 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: menções e comentários que você coletou.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: agrupa o que as pessoas dizem sobre a marca e o tema.
4. Preencha a saída: tabela: Tema, Sentimento, Exemplo, Ação.
5. Rode as três verificações e passe o resultado para CE-15.

**Modelo de saída.** Tabela: Tema, Sentimento, Exemplo, Ação. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais menções e comentários que você coletou da Forkcast. Saída: tabela: Tema, Sentimento, Exemplo, Ação, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e menções e comentários que você coletou.

**Passa o bastão para.** CE-15 Relatório da Comunidade.

### CE-09 Repostagem de Conteúdo de Clientes

**Para que serve.** Define regras para repostar publicações de clientes.

**Quando usar.** Quando clientes marcarem a marca.

**O que colar.** O arquivo de Contexto de Marca. Publicações marcadas e permissões.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill CE-09, Repostagem de Conteúdo de Clientes.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill define regras para repostar publicações de clientes.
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
1. Checklist: Permissão, Crédito, Regras de edição, Rascunho de mensagem.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de DR-07 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: publicações marcadas e permissões.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: define regras para repostar publicações de clientes.
4. Preencha a saída: checklist: Permissão, Crédito, Regras de edição, Rascunho de mensagem.
5. Rode as três verificações e passe o resultado para DR-07.

**Modelo de saída.** Checklist: Permissão, Crédito, Regras de edição, Rascunho de mensagem. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais publicações marcadas e permissões da Forkcast. Saída: checklist: Permissão, Crédito, Regras de edição, Rascunho de mensagem, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e publicações marcadas e permissões.

**Passa o bastão para.** DR-07 Plano de Publicação Cruzada.

### CE-10 Plano de Live

**Para que serve.** Planeja uma sessão de vídeo ao vivo.

**Quando usar.** Mensalmente ou em lançamentos.

**O que colar.** O arquivo de Contexto de Marca. Tema e apresentador.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill CE-10, Plano de Live.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill planeja uma sessão de vídeo ao vivo.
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
1. Roteiro de execução: Horários, Blocos, Perguntas, Chamada para ação.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CE-11 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: tema e apresentador.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeja uma sessão de vídeo ao vivo.
4. Preencha a saída: roteiro de execução: Horários, Blocos, Perguntas, Chamada para ação.
5. Rode as três verificações e passe o resultado para CE-11.

**Modelo de saída.** Roteiro de execução: Horários, Blocos, Perguntas, Chamada para ação. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais tema e apresentador da Forkcast. Saída: roteiro de execução: Horários, Blocos, Perguntas, Chamada para ação, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e tema e apresentador.

**Passa o bastão para.** CE-11 Plano de AMA.

### CE-11 Plano de AMA

**Para que serve.** Planeja uma sessão de perguntas e respostas abertas (AMA, ask me anything).

**Quando usar.** Em lançamentos ou marcos.

**O que colar.** O arquivo de Contexto de Marca. Apresentador, tema, plataforma.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill CE-11, Plano de AMA.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill planeja uma sessão de perguntas e respostas abertas (AMA, ask me anything).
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
1. Plano: Divulgação, Perguntas iniciais, Regras, Acompanhamento.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CE-02 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: apresentador, tema, plataforma.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeja uma sessão de perguntas e respostas abertas (AMA, ask me anything).
4. Preencha a saída: plano: Divulgação, Perguntas iniciais, Regras, Acompanhamento.
5. Rode as três verificações e passe o resultado para CE-02.

**Modelo de saída.** Plano: Divulgação, Perguntas iniciais, Regras, Acompanhamento. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais apresentador, tema, plataforma da Forkcast. Saída: plano: Divulgação, Perguntas iniciais, Regras, Acompanhamento, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e apresentador, tema, plataforma.

**Passa o bastão para.** CE-02 Ideias de Vídeo-Resposta.

### CE-12 Diretrizes da Comunidade

**Para que serve.** Escreve regras para comentários e grupos.

**Quando usar.** Antes de abrir uma comunidade.

**O que colar.** O arquivo de Contexto de Marca. Valores e riscos.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill CE-12, Diretrizes da Comunidade.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill escreve regras para comentários e grupos.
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
1. Diretrizes: Faça, Não faça, O que acontece.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CE-13 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: valores e riscos.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve regras para comentários e grupos.
4. Preencha a saída: diretrizes: Faça, Não faça, O que acontece.
5. Rode as três verificações e passe o resultado para CE-13.

**Modelo de saída.** Diretrizes: Faça, Não faça, O que acontece. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais valores e riscos da Forkcast. Saída: diretrizes: Faça, Não faça, O que acontece, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e valores e riscos.

**Passa o bastão para.** CE-13 Plano de Resposta a Crises.

### CE-13 Plano de Resposta a Crises

**Para que serve.** Planeja as respostas quando algo dá errado em público.

**Quando usar.** Antes de qualquer crise e, depois, no dia.

**O que colar.** O arquivo de Contexto de Marca. O problema e os fatos.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill CE-13, Plano de Resposta a Crises.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill planeja as respostas quando algo dá errado em público.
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
1. Plano: Mensagem provisória, Quem aprova, Canais, Atualizações.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de BV-09 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: o problema e os fatos.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeja as respostas quando algo dá errado em público.
4. Preencha a saída: plano: Mensagem provisória, Quem aprova, Canais, Atualizações.
5. Rode as três verificações e passe o resultado para BV-09.

**Modelo de saída.** Plano: Mensagem provisória, Quem aprova, Canais, Atualizações. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais o problema e os fatos da Forkcast. Saída: plano: Mensagem provisória, Quem aprova, Canais, Atualizações, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e o problema e os fatos.

**Passa o bastão para.** BV-09 Limites da Marca.

### CE-14 Respostas a Avaliações

**Para que serve.** Redige respostas a avaliações de app ou produto.

**Quando usar.** Semanalmente.

**O que colar.** O arquivo de Contexto de Marca. Novas avaliações.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill CE-14, Respostas a Avaliações.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill redige respostas a avaliações de app ou produto.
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
1. Tabela: Avaliação, Resposta, Acompanhamento.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CE-15 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: novas avaliações.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: redige respostas a avaliações de app ou produto.
4. Preencha a saída: tabela: Avaliação, Resposta, Acompanhamento.
5. Rode as três verificações e passe o resultado para CE-15.

**Modelo de saída.** Tabela: Avaliação, Resposta, Acompanhamento. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais novas avaliações da Forkcast. Saída: tabela: Avaliação, Resposta, Acompanhamento, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e novas avaliações.

**Passa o bastão para.** CE-15 Relatório da Comunidade.

### CE-15 Relatório da Comunidade

**Para que serve.** Resume a saúde da comunidade a cada mês.

**Quando usar.** Mensalmente.

**O que colar.** O arquivo de Contexto de Marca. Resumo de comentários, DMs e avaliações.

**O prompt para o Claude.**

```txt
Você é meu Head of Content. Skill CE-15, Relatório da Comunidade.
Leia primeiro o meu arquivo de Contexto de Marca. Esta skill resume a saúde da comunidade a cada mês.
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
1. Relatório: Temas, Conquistas, Problemas, Ações.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de AT-07 rodar em seguida, e por quê.

Cole seus dados abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Contexto de Marca e os dados: resumo de comentários, DMs e avaliações.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: resume a saúde da comunidade a cada mês.
4. Preencha a saída: relatório: Temas, Conquistas, Problemas, Ações.
5. Rode as três verificações e passe o resultado para AT-07.

**Modelo de saída.** Relatório: Temas, Conquistas, Problemas, Ações. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto de Marca da Forkcast mais resumo de comentários, DMs e avaliações da Forkcast. Saída: relatório: Temas, Conquistas, Problemas, Ações, preenchido para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto de Marca ou nos seus dados, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ser publicada.

**Se faltar informação.** Ela pede o arquivo de Contexto de Marca e resumo de comentários, DMs e avaliações.

**Passa o bastão para.** AT-07 Revisão Mensal de Conteúdo.
