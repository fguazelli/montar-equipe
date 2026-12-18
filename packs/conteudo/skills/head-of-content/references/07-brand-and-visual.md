## Marca e Visual

Mantém cada peça alinhada à marca, em palavras e imagens.

### BV-01 Guia de Tom de Voz

**Para que serve.** Define como a marca soa, com exemplos.

**Quando usar.** Antes de escalar o conteúdo.

**O que colar.** O arquivo de Contexto da Marca. Melhores textos, público, valores.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill BV-01, Guia de Tom de Voz.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill define como a marca soa, com exemplos.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Guia: Três traços de voz, O que fazer e o que não fazer, Exemplos.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de BV-03 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: melhores textos, público, valores.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: define como a marca soa, com exemplos.
4. Preencha a saída: guia: Três traços de voz, O que fazer e o que não fazer, Exemplos.
5. Rode as três verificações e depois passe o resultado para BV-03.

**Modelo de saída.** Guia: Três traços de voz, O que fazer e o que não fazer, Exemplos. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais melhores textos, público, valores para a Forkcast. Saída: guia: Três traços de voz, O que fazer e o que não fazer, Exemplos, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e melhores textos, público, valores.

**Passa para.** BV-03 Verificador de Tom.

### BV-02 Casa de Mensagens

**Para que serve.** Define a mensagem central e as provas que a sustentam.

**Quando usar.** Antes das campanhas.

**O que colar.** O arquivo de Contexto da Marca. Fatos do produto e mapa de público.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill BV-02, Casa de Mensagens.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill define a mensagem central e as provas que a sustentam.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Casa: Mensagem central, Três pilares, Provas.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de WR-05 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: fatos do produto e mapa de público.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: define a mensagem central e as provas que a sustentam.
4. Preencha a saída: casa: Mensagem central, Três pilares, Provas.
5. Rode as três verificações e depois passe o resultado para WR-05.

**Modelo de saída.** Casa: Mensagem central, Três pilares, Provas. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais fatos do produto e mapa de público para a Forkcast. Saída: casa: Mensagem central, Três pilares, Provas, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e fatos do produto e mapa de público.

**Passa para.** WR-05 Copy de Landing Page.

### BV-03 Verificador de Tom

**Para que serve.** Confere um rascunho em relação ao guia de voz.

**Quando usar.** Antes de qualquer peça ir ao ar.

**O que colar.** O arquivo de Contexto da Marca. Guia de voz e rascunho.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill BV-03, Verificador de Tom.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill confere um rascunho em relação ao guia de voz.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Tabela: Trecho, Problema, Reescrita.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de WR-14 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: guia de voz e rascunho.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: confere um rascunho em relação ao guia de voz.
4. Preencha a saída: tabela: Trecho, Problema, Reescrita.
5. Rode as três verificações e depois passe o resultado para WR-14.

**Modelo de saída.** Tabela: Trecho, Problema, Reescrita. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais guia de voz e rascunho para a Forkcast. Saída: tabela: Trecho, Problema, Reescrita, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e guia de voz e rascunho.

**Passa para.** WR-14 Editor de Linha.

### BV-04 Briefing de Direção Visual

**Para que serve.** Define o visual de fotos, vídeos e peças gráficas.

**Quando usar.** Antes de uma gravação ou sprint de design.

**O que colar.** O arquivo de Contexto da Marca. Ativos da marca e referências.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill BV-04, Briefing de Direção Visual.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill define o visual de fotos, vídeos e peças gráficas.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Briefing: Clima, Cores, Tipografia, Enquadramento, O que fazer e o que não fazer.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de BV-06 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: ativos da marca e referências.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: define o visual de fotos, vídeos e peças gráficas.
4. Preencha a saída: briefing: Clima, Cores, Tipografia, Enquadramento, O que fazer e o que não fazer.
5. Rode as três verificações e depois passe o resultado para BV-06.

**Modelo de saída.** Briefing: Clima, Cores, Tipografia, Enquadramento, O que fazer e o que não fazer. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais ativos da marca e referências para a Forkcast. Saída: briefing: Clima, Cores, Tipografia, Enquadramento, O que fazer e o que não fazer, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e ativos da marca e referências.

**Passa para.** BV-06 Briefing de Pedido de Design.

### BV-05 Briefing de Thumbnail

**Para que serve.** Briefa uma thumbnail ou imagem de capa.

**Quando usar.** Antes de postar vídeo longo ou carrosséis.

**O que colar.** O arquivo de Contexto da Marca. Título e frame principal.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill BV-05, Briefing de Thumbnail.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill briefa uma thumbnail ou imagem de capa.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Briefing: Imagem principal, Texto, Contraste, Tamanho.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de BV-06 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: título e frame principal.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: briefa uma thumbnail ou imagem de capa.
4. Preencha a saída: briefing: Imagem principal, Texto, Contraste, Tamanho.
5. Rode as três verificações e depois passe o resultado para BV-06.

**Modelo de saída.** Briefing: Imagem principal, Texto, Contraste, Tamanho. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais título e frame principal para a Forkcast. Saída: briefing: Imagem principal, Texto, Contraste, Tamanho, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e título e frame principal.

**Passa para.** BV-06 Briefing de Pedido de Design.

### BV-06 Briefing de Pedido de Design

**Para que serve.** Escreve um pedido claro para o designer.

**Quando usar.** Para qualquer tarefa de design.

**O que colar.** O arquivo de Contexto da Marca. A necessidade e o prazo.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill BV-06, Briefing de Pedido de Design.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill escreve um pedido claro para o designer.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Briefing: Objetivo, Tamanhos, Texto, Referências, Prazo.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de BV-14 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: a necessidade e o prazo.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve um pedido claro para o designer.
4. Preencha a saída: briefing: Objetivo, Tamanhos, Texto, Referências, Prazo.
5. Rode as três verificações e depois passe o resultado para BV-14.

**Modelo de saída.** Briefing: Objetivo, Tamanhos, Texto, Referências, Prazo. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais a necessidade e o prazo para a Forkcast. Saída: briefing: Objetivo, Tamanhos, Texto, Referências, Prazo, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e a necessidade e o prazo.

**Passa para.** BV-14 Auditoria de Consistência da Marca.

### BV-07 Plano de Biblioteca de Templates

**Para que serve.** Planeja templates reutilizáveis para posts recorrentes.

**Quando usar.** Quando o design está demorando demais.

**O que colar.** O arquivo de Contexto da Marca. Tipos de post recorrentes.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill BV-07, Plano de Biblioteca de Templates.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill planeja templates reutilizáveis para posts recorrentes.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Tabela: Template, Uso, Tamanhos, Responsável.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de BV-06 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: tipos de post recorrentes.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeja templates reutilizáveis para posts recorrentes.
4. Preencha a saída: tabela: Template, Uso, Tamanhos, Responsável.
5. Rode as três verificações e depois passe o resultado para BV-06.

**Modelo de saída.** Tabela: Template, Uso, Tamanhos, Responsável. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais tipos de post recorrentes para a Forkcast. Saída: tabela: Template, Uso, Tamanhos, Responsável, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e tipos de post recorrentes.

**Passa para.** BV-06 Briefing de Pedido de Design.

### BV-08 Briefing de Ensaio Fotográfico

**Para que serve.** Planeja um ensaio fotográfico com lista de planos.

**Quando usar.** Antes de um ensaio.

**O que colar.** O arquivo de Contexto da Marca. Produtos, locais, usos.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill BV-08, Briefing de Ensaio Fotográfico.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill planeja um ensaio fotográfico com lista de planos.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Briefing: Objetivo, Lista de planos, Pessoas, Objetos de cena, Cronograma.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de SV-04 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: produtos, locais, usos.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeja um ensaio fotográfico com lista de planos.
4. Preencha a saída: briefing: Objetivo, Lista de planos, Pessoas, Objetos de cena, Cronograma.
5. Rode as três verificações e depois passe o resultado para SV-04.

**Modelo de saída.** Briefing: Objetivo, Lista de planos, Pessoas, Objetos de cena, Cronograma. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais produtos, locais, usos para a Forkcast. Saída: briefing: Objetivo, Lista de planos, Pessoas, Objetos de cena, Cronograma, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e produtos, locais, usos.

**Passa para.** SV-04 Lista de Planos.

### BV-09 Limites da Marca

**Para que serve.** Lista os temas, palavras e imagens que a marca evita.

**Quando usar.** Antes de trends, notícias ou trabalho com creators.

**O que colar.** O arquivo de Contexto da Marca. Valores da marca e problemas anteriores.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill BV-09, Limites da Marca.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill lista os temas, palavras e imagens que a marca evita.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Listas: Nunca dizer, Nunca mostrar, Perguntar antes.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de SV-09, ED-10 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: valores da marca e problemas anteriores.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: lista os temas, palavras e imagens que a marca evita.
4. Preencha a saída: listas: Nunca dizer, Nunca mostrar, Perguntar antes.
5. Rode as três verificações e depois passe o resultado para SV-09, ED-10.

**Modelo de saída.** Listas: Nunca dizer, Nunca mostrar, Perguntar antes. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais valores da marca e problemas anteriores para a Forkcast. Saída: listas: Nunca dizer, Nunca mostrar, Perguntar antes, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e valores da marca e problemas anteriores.

**Passa para.** SV-09 Checagem de Aderência a Tendências, ED-10 Checagem de Newsjacking.

### BV-10 Verificador de Alegações

**Para que serve.** Encontra alegações que precisam de prova ou revisão jurídica.

**Quando usar.** Antes de qualquer anúncio, página ou post com uma alegação.

**O que colar.** O arquivo de Contexto da Marca. Rascunho e fontes.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill BV-10, Verificador de Alegações.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill encontra alegações que precisam de prova ou revisão jurídica.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Tabela: Alegação, Risco, Prova disponível, Ação.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de WR-15 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: rascunho e fontes.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: encontra alegações que precisam de prova ou revisão jurídica.
4. Preencha a saída: tabela: Alegação, Risco, Prova disponível, Ação.
5. Rode as três verificações e depois passe o resultado para WR-15.

**Modelo de saída.** Tabela: Alegação, Risco, Prova disponível, Ação. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais rascunho e fontes para a Forkcast. Saída: tabela: Alegação, Risco, Prova disponível, Ação, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e rascunho e fontes.

**Passa para.** WR-15 Checagem de Fatos.

### BV-11 Banco de Provas

**Para que serve.** Guarda provas aprovadas com suas fontes.

**Quando usar.** De forma contínua.

**O que colar.** O arquivo de Contexto da Marca. Avaliações, dados e depoimentos que você tem com permissão.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill BV-11, Banco de Provas.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill guarda provas aprovadas com suas fontes.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Tabela: Prova, Fonte, Permissão, Onde usar.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de BV-02 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: avaliações, dados e depoimentos que você tem com permissão.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: guarda provas aprovadas com suas fontes.
4. Preencha a saída: tabela: Prova, Fonte, Permissão, Onde usar.
5. Rode as três verificações e depois passe o resultado para BV-02.

**Modelo de saída.** Tabela: Prova, Fonte, Permissão, Onde usar. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais avaliações, dados e depoimentos que você tem com permissão para a Forkcast. Saída: tabela: Prova, Fonte, Permissão, Onde usar, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e avaliações, dados e depoimentos que você tem com permissão.

**Passa para.** BV-02 Casa de Mensagens.

### BV-12 Verificação de Acessibilidade

**Para que serve.** Confere legendas, contraste e texto alternativo.

**Quando usar.** Antes de postar.

**O que colar.** O arquivo de Contexto da Marca. Rascunho do post ou descrição do vídeo.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill BV-12, Verificação de Acessibilidade.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill confere legendas, contraste e texto alternativo.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Checklist: Legendas, Texto alternativo, Contraste, Tamanho do texto, Correções.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de SV-15 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: rascunho do post ou descrição do vídeo.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: confere legendas, contraste e texto alternativo.
4. Preencha a saída: checklist: Legendas, Texto alternativo, Contraste, Tamanho do texto, Correções.
5. Rode as três verificações e depois passe o resultado para SV-15.

**Modelo de saída.** Checklist: Legendas, Texto alternativo, Contraste, Tamanho do texto, Correções. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais rascunho do post ou descrição do vídeo para a Forkcast. Saída: checklist: Legendas, Texto alternativo, Contraste, Tamanho do texto, Correções, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e rascunho do post ou descrição do vídeo.

**Passa para.** SV-15 Revisão de Vídeo.

### BV-13 Briefing de Localização

**Para que serve.** Briefa conteúdo para outro idioma ou mercado.

**Quando usar.** Ao entrar em um novo mercado.

**O que colar.** O arquivo de Contexto da Marca. Mercado, idioma, conteúdo.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill BV-13, Briefing de Localização.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill briefa conteúdo para outro idioma ou mercado.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Briefing: Mercado, Mudanças, Palavras a evitar, Etapa de revisão.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de BV-03 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: mercado, idioma, conteúdo.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: briefa conteúdo para outro idioma ou mercado.
4. Preencha a saída: briefing: Mercado, Mudanças, Palavras a evitar, Etapa de revisão.
5. Rode as três verificações e depois passe o resultado para BV-03.

**Modelo de saída.** Briefing: Mercado, Mudanças, Palavras a evitar, Etapa de revisão. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais mercado, idioma, conteúdo para a Forkcast. Saída: briefing: Mercado, Mudanças, Palavras a evitar, Etapa de revisão, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e mercado, idioma, conteúdo.

**Passa para.** BV-03 Verificador de Tom.

### BV-14 Auditoria de Consistência da Marca

**Para que serve.** Revisa posts recentes quanto à consistência da marca.

**Quando usar.** Trimestralmente.

**O que colar.** O arquivo de Contexto da Marca. Descrição dos últimos 20 posts.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill BV-14, Auditoria de Consistência da Marca.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill revisa posts recentes quanto à consistência da marca.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Tabela: Post, Voz, Visual, Ajuste.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de BV-01 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: descrição dos últimos 20 posts.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: revisa posts recentes quanto à consistência da marca.
4. Preencha a saída: tabela: Post, Voz, Visual, Ajuste.
5. Rode as três verificações e depois passe o resultado para BV-01.

**Modelo de saída.** Tabela: Post, Voz, Visual, Ajuste. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais descrição dos últimos 20 posts para a Forkcast. Saída: tabela: Post, Voz, Visual, Ajuste, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e descrição dos últimos 20 posts.

**Passa para.** BV-01 Guia de Tom de Voz.

### BV-15 Lista de Pode e Não Pode

**Para que serve.** Escreve uma lista de uma página com o que a marca pode e não pode fazer.

**Quando usar.** Para novos integrantes do time e creators.

**O que colar.** O arquivo de Contexto da Marca. Guia de voz e limites.

**O prompt para o Claude.**

```txt
Você é meu Head de Conteúdo. Skill BV-15, Lista de Pode e Não Pode.
Leia primeiro meu arquivo de Contexto da Marca. Esta skill escreve uma lista de uma página com o que a marca pode e não pode fazer.
Use apenas meu arquivo de Contexto da Marca e o material abaixo. Se faltar
algum fato necessário, peça antes de começar. Se eu ainda não tiver dados,
entregue uma versão que funcione sem eles e diga o que começar a medir.
Declare cada premissa em uma linha. Não invente views, seguidores,
resultados, taxas ou dados. Nunca prometa views, seguidores, alcance ou
vendas. Nunca diga que publicou, respondeu ou viu alguma conta. Mantenha
números orgânicos e pagos separados. Escreva frases simples, com menos de
25 palavras. Sem travessões.

Responda com:
1. Duas listas de dez pontos cada.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual de CU-11 rodar em seguida, e por quê.

Cole seus insumos abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os insumos: guia de voz e limites.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve uma lista de uma página com o que a marca pode e não pode fazer.
4. Preencha a saída: duas listas de dez pontos cada.
5. Rode as três verificações e depois passe o resultado para CU-11.

**Modelo de saída.** Duas listas de dez pontos cada. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais guia de voz e limites para a Forkcast. Saída: duas listas de dez pontos cada, para a Forkcast, com todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Contexto da Marca ou nos seus insumos, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Nenhuma promessa de views, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e guia de voz e limites.

**Passa para.** CU-11 Onboarding de Creators.
