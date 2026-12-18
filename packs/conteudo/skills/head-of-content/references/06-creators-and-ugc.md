## Creators e UGC

Encontra, briefa e gerencia creators que gravam pela marca.

### CU-01 Plano do Programa de Creators

**Para que serve.** Planeja quantos creators, o que eles produzem e como são pagos.

**Quando usar.** Antes de trabalhar com creators.

**O que colar.** O arquivo de Contexto da Marca. Metas, orçamento, produto.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill CU-01, Plano do Programa de Creators.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill planeja quantos creators, o que eles produzem e como são pagos.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Plano: Meta, Número de creators, Conteúdos por mês, Modelo de pagamento, Direitos, Cronograma.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CU-02, CU-05 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: metas, orçamento, produto.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeja quantos creators, o que eles produzem e como são pagos.
4. Preencha a saída: plano: Meta, Número de creators, Conteúdos por mês, Modelo de pagamento, Direitos, Cronograma.
5. Rode as três verificações e depois passe o resultado para CU-02, CU-05.

**Modelo de saída.** Plano: Meta, Número de creators, Conteúdos por mês, Modelo de pagamento, Direitos, Cronograma. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais metas, orçamento, produto para a Forkcast. Saída: plano: Meta, Número de creators, Conteúdos por mês, Modelo de pagamento, Direitos, Cronograma, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e metas, orçamento, produto.

**Passa para.** CU-02 Localizador de Creators, CU-05 Briefing de Creator.

### CU-02 Localizador de Creators

**Para que serve.** Define o perfil de creator e onde procurar.

**Quando usar.** Ao iniciar ou ampliar o time de creators.

**O que colar.** O arquivo de Contexto da Marca. Mapa de público e pilares.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill CU-02, Localizador de Creators.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill define o perfil de creator e onde procurar.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Perfil: Nicho, Público, Estilo, Onde procurar, Termos de busca.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CU-03 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: mapa de público e pilares.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: define o perfil de creator e onde procurar.
4. Preencha a saída: perfil: Nicho, Público, Estilo, Onde procurar, Termos de busca.
5. Rode as três verificações e depois passe o resultado para CU-03.

**Modelo de saída.** Perfil: Nicho, Público, Estilo, Onde procurar, Termos de busca. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais mapa de público e pilares para a Forkcast. Saída: perfil: Nicho, Público, Estilo, Onde procurar, Termos de busca, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e mapa de público e pilares.

**Passa para.** CU-03 Pontuador de Fit.

### CU-03 Pontuador de Fit

**Para que serve.** Pontua um creator em relação ao perfil da marca.

**Quando usar.** Antes do primeiro contato.

**O que colar.** O arquivo de Contexto da Marca. Notas sobre um creator que você analisou.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill CU-03, Pontuador de Fit.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill pontua um creator em relação ao perfil da marca.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Tabela: Critério, Nota de 1 a 5, Observação, Total, Veredito.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CU-04 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: notas sobre um creator que você analisou.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: pontua um creator em relação ao perfil da marca.
4. Preencha a saída: tabela: Critério, Nota de 1 a 5, Observação, Total, Veredito.
5. Rode as três verificações e depois passe o resultado para CU-04.

**Modelo de saída.** Tabela: Critério, Nota de 1 a 5, Observação, Total, Veredito. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais notas sobre um creator que você analisou para a Forkcast. Saída: tabela: Critério, Nota de 1 a 5, Observação, Total, Veredito, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e notas sobre um creator que você analisou.

**Passa para.** CU-04 DMs de Abordagem.

### CU-04 DMs de Abordagem

**Para que serve.** Escreve as primeiras mensagens para creators.

**Quando usar.** Depois que um creator passa na pontuação de fit.

**O que colar.** O arquivo de Contexto da Marca. Notas sobre o creator e a oferta.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill CU-04, DMs de Abordagem.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill escreve as primeiras mensagens para creators.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Três rascunhos de mensagem e um follow-up.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CU-05 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: notas sobre o creator e a oferta.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve as primeiras mensagens para creators.
4. Preencha a saída: três rascunhos de mensagem e um follow-up.
5. Rode as três verificações e depois passe o resultado para CU-05.

**Modelo de saída.** Três rascunhos de mensagem e um follow-up. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais notas sobre o creator e a oferta para a Forkcast. Saída: três rascunhos de mensagem e um follow-up, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e notas sobre o creator e a oferta.

**Passa para.** CU-05 Briefing de Creator.

### CU-05 Briefing de Creator

**Para que serve.** Escreve um briefing a partir do qual o creator consegue gravar.

**Quando usar.** Antes de qualquer creator gravar.

**O que colar.** O arquivo de Contexto da Marca. Fatos do produto, hook, mensagem principal, direitos.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill CU-05, Briefing de Creator.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill escreve um briefing a partir do qual o creator consegue gravar.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Briefing: Objetivo, Opções de hook, O que mostrar, O que não dizer, Duração, Prazo, Direitos.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CU-06, CU-07 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: fatos do produto, hook, mensagem principal, direitos.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve um briefing a partir do qual o creator consegue gravar.
4. Preencha a saída: briefing: Objetivo, Opções de hook, O que mostrar, O que não dizer, Duração, Prazo, Direitos.
5. Rode as três verificações e depois passe o resultado para CU-06, CU-07.

**Modelo de saída.** Briefing: Objetivo, Opções de hook, O que mostrar, O que não dizer, Duração, Prazo, Direitos. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais fatos do produto, hook, mensagem principal, direitos para a Forkcast. Saída: briefing: Objetivo, Opções de hook, O que mostrar, O que não dizer, Duração, Prazo, Direitos, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e fatos do produto, hook, mensagem principal, direitos.

**Passa para.** CU-06 Roteirista de UGC, CU-07 Lista de Planos de UGC.

### CU-06 Roteirista de UGC

**Para que serve.** Escreve roteiros soltos que soam como um usuário real.

**Quando usar.** Junto com cada briefing de creator.

**O que colar.** O arquivo de Contexto da Marca. O briefing.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill CU-06, Roteirista de UGC.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill escreve roteiros soltos que soam como um usuário real.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Três roteiros com Tempo, Visual, Fala.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CU-07 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: o briefing.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve roteiros soltos que soam como um usuário real.
4. Preencha a saída: três roteiros com Tempo, Visual, Fala.
5. Rode as três verificações e depois passe o resultado para CU-07.

**Modelo de saída.** Três roteiros com Tempo, Visual, Fala. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o briefing para a Forkcast. Saída: três roteiros com Tempo, Visual, Fala, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e o briefing.

**Passa para.** CU-07 Lista de Planos de UGC.

### CU-07 Lista de Planos de UGC

**Para que serve.** Lista os planos que o creator deve capturar.

**Quando usar.** Junto com cada briefing de creator.

**O que colar.** O arquivo de Contexto da Marca. O roteiro.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill CU-07, Lista de Planos de UGC.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill lista os planos que o creator deve capturar.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Tabela: Plano, Enquadramento, Ação, Duração.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CU-12 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: o roteiro.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: lista os planos que o creator deve capturar.
4. Preencha a saída: tabela: Plano, Enquadramento, Ação, Duração.
5. Rode as três verificações e depois passe o resultado para CU-12.

**Modelo de saída.** Tabela: Plano, Enquadramento, Ação, Duração. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o roteiro para a Forkcast. Saída: tabela: Plano, Enquadramento, Ação, Duração, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e o roteiro.

**Passa para.** CU-12 Revisão de Conteúdo de Creator.

### CU-08 Verificador de Cachê

**Para que serve.** Confere um valor cotado em relação ao escopo e ao orçamento.

**Quando usar.** Quando um creator envia um valor.

**O que colar.** O arquivo de Contexto da Marca. A cotação, o escopo, o orçamento.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill CU-08, Verificador de Cachê.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill confere um valor cotado em relação ao escopo e ao orçamento.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Veredito: Aceitar, Contrapropor ou Recusar, com uma linha de contraproposta.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CU-09 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: a cotação, o escopo, o orçamento.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: confere um valor cotado em relação ao escopo e ao orçamento.
4. Preencha a saída: veredito: Aceitar, Contrapropor ou Recusar, com uma linha de contraproposta.
5. Rode as três verificações e depois passe o resultado para CU-09.

**Modelo de saída.** Veredito: Aceitar, Contrapropor ou Recusar, com uma linha de contraproposta. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais a cotação, o escopo, o orçamento para a Forkcast. Saída: veredito: Aceitar, Contrapropor ou Recusar, com uma linha de contraproposta, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e a cotação, o escopo, o orçamento.

**Passa para.** CU-09 Direitos de Uso.

### CU-09 Direitos de Uso

**Para que serve.** Lista os direitos a combinar antes de usar o conteúdo.

**Quando usar.** Antes de fechar com qualquer creator.

**O que colar.** O arquivo de Contexto da Marca. Onde o conteúdo vai rodar e por quanto tempo.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill CU-09, Direitos de Uso.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill lista os direitos a combinar antes de usar o conteúdo.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Checklist: Plataformas, Uso pago, Prazo, Edições, Exclusividade.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CU-10 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: onde o conteúdo vai rodar e por quanto tempo.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: lista os direitos a combinar antes de usar o conteúdo.
4. Preencha a saída: checklist: Plataformas, Uso pago, Prazo, Edições, Exclusividade.
5. Rode as três verificações e depois passe o resultado para CU-10.

**Modelo de saída.** Checklist: Plataformas, Uso pago, Prazo, Edições, Exclusividade. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais onde o conteúdo vai rodar e por quanto tempo para a Forkcast. Saída: checklist: Plataformas, Uso pago, Prazo, Edições, Exclusividade, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e onde o conteúdo vai rodar e por quanto tempo.

**Passa para.** CU-10 Briefing de Whitelisting.

### CU-10 Briefing de Whitelisting

**Para que serve.** Prepara as anotações para rodar anúncios pela conta de um creator.

**Quando usar.** Quando o time de mídia paga quiser rodar conteúdo de creator.

**O que colar.** O arquivo de Contexto da Marca. Creator, direitos, plano de anúncios.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill CU-10, Briefing de Whitelisting.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill prepara as anotações para rodar anúncios pela conta de um creator.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Briefing: Acessos necessários, Direitos, Datas, Aprovações.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CU-15 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: creator, direitos, plano de anúncios.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: prepara as anotações para rodar anúncios pela conta de um creator.
4. Preencha a saída: briefing: Acessos necessários, Direitos, Datas, Aprovações.
5. Rode as três verificações e depois passe o resultado para CU-15.

**Modelo de saída.** Briefing: Acessos necessários, Direitos, Datas, Aprovações. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais creator, direitos, plano de anúncios para a Forkcast. Saída: briefing: Acessos necessários, Direitos, Datas, Aprovações, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e creator, direitos, plano de anúncios.

**Passa para.** CU-15 Repasse de Orgânico para Pago.

### CU-11 Onboarding de Creators

**Para que serve.** Escreve o kit de boas-vindas para novos creators.

**Quando usar.** Quando um creator fecha com a marca.

**O que colar.** O arquivo de Contexto da Marca. Contexto da marca e regras de briefing.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill CU-11, Onboarding de Creators.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill escreve o kit de boas-vindas para novos creators.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Kit: Boas-vindas, Básico da marca, O que fazer e o que não fazer, Processo, Contatos.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CU-05 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: contexto da marca e regras de briefing.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve o kit de boas-vindas para novos creators.
4. Preencha a saída: kit: Boas-vindas, Básico da marca, O que fazer e o que não fazer, Processo, Contatos.
5. Rode as três verificações e depois passe o resultado para CU-05.

**Modelo de saída.** Kit: Boas-vindas, Básico da marca, O que fazer e o que não fazer, Processo, Contatos. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais contexto da marca e regras de briefing para a Forkcast. Saída: kit: Boas-vindas, Básico da marca, O que fazer e o que não fazer, Processo, Contatos, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e contexto da marca e regras de briefing.

**Passa para.** CU-05 Briefing de Creator.

### CU-12 Revisão de Conteúdo de Creator

**Para que serve.** Revisa os vídeos dos creators em relação ao briefing.

**Quando usar.** Quando os rascunhos chegam.

**O que colar.** O arquivo de Contexto da Marca. O briefing e a descrição do rascunho.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill CU-12, Revisão de Conteúdo de Creator.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill revisa os vídeos dos creators em relação ao briefing.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Tabela: Ponto do briefing, Atendido ou Não atendido, Pedido de ajuste.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CU-13 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: o briefing e a descrição do rascunho.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: revisa os vídeos dos creators em relação ao briefing.
4. Preencha a saída: tabela: Ponto do briefing, Atendido ou Não atendido, Pedido de ajuste.
5. Rode as três verificações e depois passe o resultado para CU-13.

**Modelo de saída.** Tabela: Ponto do briefing, Atendido ou Não atendido, Pedido de ajuste. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o briefing e a descrição do rascunho para a Forkcast. Saída: tabela: Ponto do briefing, Atendido ou Não atendido, Pedido de ajuste, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e o briefing e a descrição do rascunho.

**Passa para.** CU-13 Scorecard de Creators.

### CU-13 Scorecard de Creators

**Para que serve.** Pontua cada creator ao fim de cada mês.

**Quando usar.** Mensalmente.

**O que colar.** O arquivo de Contexto da Marca. Notas de entrega e resultados.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill CU-13, Scorecard de Creators.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill pontua cada creator ao fim de cada mês.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Tabela: Creator, No prazo, Qualidade, Resultados, Manter ou Dispensar.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CU-14 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: notas de entrega e resultados.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: pontua cada creator ao fim de cada mês.
4. Preencha a saída: tabela: Creator, No prazo, Qualidade, Resultados, Manter ou Dispensar.
5. Rode as três verificações e depois passe o resultado para CU-14.

**Modelo de saída.** Tabela: Creator, No prazo, Qualidade, Resultados, Manter ou Dispensar. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais notas de entrega e resultados para a Forkcast. Saída: tabela: Creator, No prazo, Qualidade, Resultados, Manter ou Dispensar, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e notas de entrega e resultados.

**Passa para.** CU-14 Programa de Embaixadores.

### CU-14 Programa de Embaixadores

**Para que serve.** Planeja um programa de longo prazo para os melhores creators.

**Quando usar.** Quando os creators entregam bons resultados ao longo de meses.

**O que colar.** O arquivo de Contexto da Marca. Principais creators e orçamento.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill CU-14, Programa de Embaixadores.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill planeja um programa de longo prazo para os melhores creators.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Plano: Níveis, Benefícios, Obrigações, Duração.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CU-01 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: principais creators e orçamento.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeja um programa de longo prazo para os melhores creators.
4. Preencha a saída: plano: Níveis, Benefícios, Obrigações, Duração.
5. Rode as três verificações e depois passe o resultado para CU-01.

**Modelo de saída.** Plano: Níveis, Benefícios, Obrigações, Duração. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais principais creators e orçamento para a Forkcast. Saída: plano: Níveis, Benefícios, Obrigações, Duração, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e principais creators e orçamento.

**Passa para.** CU-01 Plano do Programa de Creators.

### CU-15 Repasse de Orgânico para Pago

**Para que serve.** Empacota os vencedores orgânicos para o time de mídia paga.

**Quando usar.** Quando um vídeo orgânico supera a sua mediana.

**O que colar.** O arquivo de Contexto da Marca. Posts vencedores e direitos.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill CU-15, Repasse de Orgânico para Pago.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill empacota os vencedores orgânicos para o time de mídia paga.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Tabela: Post, Por que venceu, Situação dos direitos, Teste de anúncio sugerido.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de AT-09 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: posts vencedores e direitos.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: empacota os vencedores orgânicos para o time de mídia paga.
4. Preencha a saída: tabela: Post, Por que venceu, Situação dos direitos, Teste de anúncio sugerido.
5. Rode as três verificações e depois passe o resultado para AT-09.

**Modelo de saída.** Tabela: Post, Por que venceu, Situação dos direitos, Teste de anúncio sugerido. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais posts vencedores e direitos para a Forkcast. Saída: tabela: Post, Por que venceu, Situação dos direitos, Teste de anúncio sugerido, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e posts vencedores e direitos.

**Passa para.** AT-09 Planejador de Experimentos.

Quer creators gravando e postando por você em escala, junto com seus anúncios pagos? A UGC Ninja faz distribuição orgânica de UGC para apps, jogos e marcas de consumo. Agende uma conversa pela página de recursos.
