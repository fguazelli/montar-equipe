## Estratégia Social

Decide quais plataformas usar, o que publicar e como é um bom resultado.

### SS-01 Auditoria Social

**Para que serve.** Revisa todas as contas e posts recentes e aponta o que manter, corrigir e parar.

**Quando usar.** No começo, ou quando a publicação parece aleatória.

**O que colar.** O arquivo de Contexto da Marca. Seus últimos 30 posts por plataforma, com visualizações, salvamentos, compartilhamentos e comentários.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill SS-01, Auditoria Social.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill revisa
todas as contas e posts recentes e aponta o que manter, corrigir e
parar.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, valores ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme que
publicou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Plataforma, Post, Resultado, Manter/Corrigir/Parar,
   Motivo.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (SS-04,
   AR-03), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: seus últimos 30 posts por plataforma, com visualizações, salvamentos, compartilhamentos e comentários.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: revisa todas as contas e posts recentes e aponta o que manter, corrigir e parar.
4. Preencha a saída: tabela: Plataforma, Post, Resultado, Manter/Corrigir/Parar, Motivo.
5. Faça as três verificações e passe o resultado para SS-04, AR-03.

**Modelo de saída.** Tabela: Plataforma, Post, Resultado, Manter/Corrigir/Parar, Motivo. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais seus últimos 30 posts por plataforma, com visualizações, salvamentos, compartilhamentos e comentários. Saída: tabela: Plataforma, Post, Resultado, Manter/Corrigir/Parar, Motivo, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e seus últimos 30 posts por plataforma, com visualizações, salvamentos, compartilhamentos e comentários.

**Passa para.** SS-04 Pilares de Conteúdo, AR-03 Localizador de Formatos Vencedores.

### SS-02 Perfil de Público

**Para que serve.** Descreve quem segue, quem deveria seguir e o que essas pessoas querem.

**Quando usar.** Antes de qualquer plano.

**O que colar.** O arquivo de Contexto da Marca. Perguntas, comentários e avaliações de clientes.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill SS-02, Perfil de Público.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill descreve
quem segue, quem deveria seguir e o que essas pessoas querem.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, valores ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme que
publicou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Segmento, Quer, Teme, Plataformas, Palavras que usa.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (SS-04,
   SS-03), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: perguntas, comentários e avaliações de clientes.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: descreve quem segue, quem deveria seguir e o que essas pessoas querem.
4. Preencha a saída: tabela: Segmento, Quer, Teme, Plataformas, Palavras que usa.
5. Faça as três verificações e passe o resultado para SS-04, SS-03.

**Modelo de saída.** Tabela: Segmento, Quer, Teme, Plataformas, Palavras que usa. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais perguntas, comentários e avaliações de clientes. Saída: tabela: Segmento, Quer, Teme, Plataformas, Palavras que usa, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e perguntas, comentários e avaliações de clientes.

**Passa para.** SS-04 Pilares de Conteúdo, SS-03 Seletor de Plataformas.

### SS-03 Seletor de Plataformas

**Para que serve.** Escolhe as plataformas que valem o tempo e o papel de cada uma.

**Quando usar.** Quando você está espalhado em plataformas demais.

**O que colar.** O arquivo de Contexto da Marca. Plataformas atuais, número de seguidores e horas da equipe.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill SS-03, Seletor de Plataformas.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill escolhe
as plataformas que valem o tempo e o papel de cada uma.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, valores ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme que
publicou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Plataforma, Papel, Formatos, Posts por semana, Manter ou
   Abandonar.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (SS-09,
   CL-01), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: plataformas atuais, número de seguidores e horas da equipe.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escolhe as plataformas que valem o tempo e o papel de cada uma.
4. Preencha a saída: tabela: Plataforma, Papel, Formatos, Posts por semana, Manter ou Abandonar.
5. Faça as três verificações e passe o resultado para SS-09, CL-01.

**Modelo de saída.** Tabela: Plataforma, Papel, Formatos, Posts por semana, Manter ou Abandonar. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais plataformas atuais, número de seguidores e horas da equipe. Saída: tabela: Plataforma, Papel, Formatos, Posts por semana, Manter ou Abandonar, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e plataformas atuais, número de seguidores e horas da equipe.

**Passa para.** SS-09 Plano de Frequência de Postagem, CL-01 Calendário Mensal.

### SS-04 Pilares de Conteúdo

**Para que serve.** Define de três a cinco temas sobre os quais a marca publica.

**Quando usar.** No início, quando os posts parecem aleatórios, ou a cada trimestre.

**O que colar.** O arquivo de Contexto da Marca. Seus 10 melhores e 10 piores posts e as principais dúvidas dos clientes.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill SS-04, Pilares de Conteúdo.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill define de
três a cinco temas sobre os quais a marca publica.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, valores ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme que
publicou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Pilar, Para quem é, Por que importa, 5 ideias de post,
   Ligação com o produto, Evidência.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (CL-01,
   CW-02, CL-05 ), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: seus 10 melhores e 10 piores posts e as principais dúvidas dos clientes.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: define de três a cinco temas sobre os quais a marca publica.
4. Preencha a saída: tabela: Pilar, Para quem é, Por que importa, 5 ideias de post, Ligação com o produto, Evidência.
5. Faça as três verificações e passe o resultado para CL-01, CW-02, CL-05.

**Modelo de saída.** Tabela: Pilar, Para quem é, Por que importa, 5 ideias de post, Ligação com o produto, Evidência. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais seus 10 melhores e 10 piores posts e as principais dúvidas dos clientes. Saída: tabela: Pilar, Para quem é, Por que importa, 5 ideias de post, Ligação com o produto, Evidência, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e seus 10 melhores e 10 piores posts e as principais dúvidas dos clientes.

**Passa para.** CL-01 Calendário Mensal, CW-02 Banco de Hooks, CL-05 Planejador de Séries de Conteúdo.

### SS-05 Voz da Marca nas Redes

**Para que serve.** Define como a marca soa nas redes, com exemplos.

**Quando usar.** Antes de escrever em volume.

**O que colar.** O arquivo de Contexto da Marca. Melhores posts e valores da marca.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill SS-05, Voz da Marca nas Redes.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill define
como a marca soa nas redes, com exemplos.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, valores ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme que
publicou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Guia: Três traços, O que fazer e o que não fazer, Exemplos de
   legendas e respostas.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida
   (CW-05), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: melhores posts e valores da marca.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: define como a marca soa nas redes, com exemplos.
4. Preencha a saída: guia: Três traços, O que fazer e o que não fazer, Exemplos de legendas e respostas.
5. Faça as três verificações e passe o resultado para CW-05.

**Modelo de saída.** Guia: Três traços, O que fazer e o que não fazer, Exemplos de legendas e respostas. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais melhores posts e valores da marca. Saída: guia: Três traços, O que fazer e o que não fazer, Exemplos de legendas e respostas, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e melhores posts e valores da marca.

**Passa para.** CW-05 Verificador de Tom.

### SS-06 Análise de Concorrentes nas Redes

**Para que serve.** Destrincha as contas sociais de três concorrentes escolhidos.

**Quando usar.** A cada trimestre.

**O que colar.** O arquivo de Contexto da Marca. Anotações sobre três contas de concorrentes que você viu.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill SS-06, Análise de Concorrentes
nas Redes.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill
destrincha as contas sociais de três concorrentes escolhidos.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, valores ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme que
publicou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Concorrente, Pilares, Formatos, Hooks, Brechas que você
   pode ocupar.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida
   (SS-04), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: anotações sobre três contas de concorrentes que você viu.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: destrincha as contas sociais de três concorrentes escolhidos.
4. Preencha a saída: tabela: Concorrente, Pilares, Formatos, Hooks, Brechas que você pode ocupar.
5. Faça as três verificações e passe o resultado para SS-04.

**Modelo de saída.** Tabela: Concorrente, Pilares, Formatos, Hooks, Brechas que você pode ocupar. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais anotações sobre três contas de concorrentes que você viu. Saída: tabela: Concorrente, Pilares, Formatos, Hooks, Brechas que você pode ocupar, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e anotações sobre três contas de concorrentes que você viu.

**Passa para.** SS-04 Pilares de Conteúdo.

### SS-07 Metas e KPIs Sociais

**Para que serve.** Define metas para as redes e os números que as acompanham.

**Quando usar.** A cada trimestre.

**O que colar.** O arquivo de Contexto da Marca. Meta do negócio e resultados do último trimestre.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill SS-07, Metas e KPIs Sociais.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill define
metas para as redes e os números que as acompanham.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, valores ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme que
publicou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Meta, Métrica, Ponto de partida, Alvo, Responsável.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida
   (AR-01), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: meta do negócio e resultados do último trimestre.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: define metas para as redes e os números que as acompanham.
4. Preencha a saída: tabela: Meta, Métrica, Ponto de partida, Alvo, Responsável.
5. Faça as três verificações e passe o resultado para AR-01.

**Modelo de saída.** Tabela: Meta, Métrica, Ponto de partida, Alvo, Responsável. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais meta do negócio e resultados do último trimestre. Saída: tabela: Meta, Métrica, Ponto de partida, Alvo, Responsável, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e meta do negócio e resultados do último trimestre.

**Passa para.** AR-01 Especificação de KPIs Sociais.

### SS-08 Plano Social Trimestral

**Para que serve.** Transforma pilares e metas em um plano de 13 semanas.

**Quando usar.** No início de cada trimestre.

**O que colar.** O arquivo de Contexto da Marca. Pilares, metas e datas importantes.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill SS-08, Plano Social Trimestral.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill
transforma pilares e metas em um plano de 13 semanas.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, valores ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme que
publicou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Semana, Pilar, Post principal, Plataformas, Meta.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida
   (CL-01), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: pilares, metas e datas importantes.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: transforma pilares e metas em um plano de 13 semanas.
4. Preencha a saída: tabela: Semana, Pilar, Post principal, Plataformas, Meta.
5. Faça as três verificações e passe o resultado para CL-01.

**Modelo de saída.** Tabela: Semana, Pilar, Post principal, Plataformas, Meta. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais pilares, metas e datas importantes. Saída: tabela: Semana, Pilar, Post principal, Plataformas, Meta, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e pilares, metas e datas importantes.

**Passa para.** CL-01 Calendário Mensal.

### SS-09 Plano de Frequência de Postagem

**Para que serve.** Define a frequência de postagem em cada plataforma para a equipe que você tem.

**Quando usar.** Quando a equipe está sobrecarregada.

**O que colar.** O arquivo de Contexto da Marca. Horas da equipe e lista de plataformas.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill SS-09, Plano de Frequência de
Postagem.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill define a
frequência de postagem em cada plataforma para a equipe que você tem.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, valores ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme que
publicou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Plataforma, Posts por semana, Formatos, Horas necessárias.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida
   (CL-09), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: horas da equipe e lista de plataformas.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: define a frequência de postagem em cada plataforma para a equipe que você tem.
4. Preencha a saída: tabela: Plataforma, Posts por semana, Formatos, Horas necessárias.
5. Faça as três verificações e passe o resultado para CL-09.

**Modelo de saída.** Tabela: Plataforma, Posts por semana, Formatos, Horas necessárias. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais horas da equipe e lista de plataformas. Saída: tabela: Plataforma, Posts por semana, Formatos, Horas necessárias, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e horas da equipe e lista de plataformas.

**Passa para.** CL-09 Plano de Produção em Lote.

### SS-10 Plano de Orçamento Social

**Para que serve.** Divide tempo e dinheiro entre creators, ferramentas e impulsionamentos.

**Quando usar.** Ao planejar os gastos.

**O que colar.** O arquivo de Contexto da Marca. Orçamento mensal e valores.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill SS-10, Plano de Orçamento
Social.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill divide
tempo e dinheiro entre creators, ferramentas e impulsionamentos.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, valores ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme que
publicou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Item, Valor mensal, Horas, Motivo.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (AR-14,
   CR-08), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: orçamento mensal e valores.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: divide tempo e dinheiro entre creators, ferramentas e impulsionamentos.
4. Preencha a saída: tabela: Item, Valor mensal, Horas, Motivo.
5. Faça as três verificações e passe o resultado para AR-14, CR-08.

**Modelo de saída.** Tabela: Item, Valor mensal, Horas, Motivo. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais orçamento mensal e valores. Saída: tabela: Item, Valor mensal, Horas, Motivo, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e orçamento mensal e valores.

**Passa para.** AR-14 Seletor de Impulsionamento, CR-08 Verificador de Cachê.

### SS-11 Plano de Monitoramento de Tendências

**Para que serve.** Define como e quando acompanhar tendências com segurança.

**Quando usar.** Mensalmente.

**O que colar.** O arquivo de Contexto da Marca. Plataformas e limites.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill SS-11, Plano de Monitoramento
de Tendências.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill define
como e quando acompanhar tendências com segurança.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, valores ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme que
publicou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Plano: Onde olhar, Com que frequência, Teste de aderência, Quem
   aprova.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida
   (TT-04), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: plataformas e limites.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: define como e quando acompanhar tendências com segurança.
4. Preencha a saída: plano: Onde olhar, Com que frequência, Teste de aderência, Quem aprova.
5. Faça as três verificações e passe o resultado para TT-04.

**Modelo de saída.** Plano: Onde olhar, Com que frequência, Teste de aderência, Quem aprova. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais plataformas e limites. Saída: plano: Onde olhar, Com que frequência, Teste de aderência, Quem aprova, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e plataformas e limites.

**Passa para.** TT-04 Checagem de Fit com Trends.

### SS-12 Mapa de Funil Social

**Para que serve.** Posiciona cada formato no primeiro contato, na consideração ou na decisão.

**Quando usar.** Quando os posts têm views mas não geram ação.

**O que colar.** O arquivo de Contexto da Marca. Formatos e o caminho de cadastro.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill SS-12, Mapa de Funil Social.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill posiciona
cada formato no primeiro contato, na consideração ou na decisão.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, valores ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme que
publicou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Etapa, Meta, Formatos, Chamada para ação.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida
   (CW-03), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: formatos e o caminho de cadastro.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: posiciona cada formato no primeiro contato, na consideração ou na decisão.
4. Preencha a saída: tabela: Etapa, Meta, Formatos, Chamada para ação.
5. Faça as três verificações e passe o resultado para CW-03.

**Modelo de saída.** Tabela: Etapa, Meta, Formatos, Chamada para ação. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais formatos e o caminho de cadastro. Saída: tabela: Etapa, Meta, Formatos, Chamada para ação, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e formatos e o caminho de cadastro.

**Passa para.** CW-03 Redator de Chamadas para Ação.

### SS-13 Calendário de Campanhas

**Para que serve.** Mapeia campanhas e lançamentos ao longo do ano.

**Quando usar.** A cada trimestre.

**O que colar.** O arquivo de Contexto da Marca. Lançamentos, ofertas e épocas do ano.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill SS-13, Calendário de Campanhas.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill mapeia
campanhas e lançamentos ao longo do ano.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, valores ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme que
publicou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Tabela: Mês, Campanha, Plataformas, Post principal.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida
   (CL-08), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: lançamentos, ofertas e épocas do ano.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: mapeia campanhas e lançamentos ao longo do ano.
4. Preencha a saída: tabela: Mês, Campanha, Plataformas, Post principal.
5. Faça as três verificações e passe o resultado para CL-08.

**Modelo de saída.** Tabela: Mês, Campanha, Plataformas, Post principal. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais lançamentos, ofertas e épocas do ano. Saída: tabela: Mês, Campanha, Plataformas, Post principal, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e lançamentos, ofertas e épocas do ano.

**Passa para.** CL-08 Plano da Semana de Lançamento.

### SS-14 Política de Redes Sociais

**Para que serve.** Escreve as regras de quem publica o quê e como.

**Quando usar.** Antes de mais pessoas publicarem pela marca.

**O que colar.** O arquivo de Contexto da Marca. Papéis da equipe e riscos.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill SS-14, Política de Redes
Sociais.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill escreve
as regras de quem publica o quê e como.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, valores ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme que
publicou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Política: Quem publica, Aprovações, O que nunca publicar, Passos em
   uma crise.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (CL-13,
   CM-05), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: papéis da equipe e riscos.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve as regras de quem publica o quê e como.
4. Preencha a saída: política: Quem publica, Aprovações, O que nunca publicar, Passos em uma crise.
5. Faça as três verificações e passe o resultado para CL-13, CM-05.

**Modelo de saída.** Política: Quem publica, Aprovações, O que nunca publicar, Passos em uma crise. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais papéis da equipe e riscos. Saída: política: Quem publica, Aprovações, O que nunca publicar, Passos em uma crise, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e papéis da equipe e riscos.

**Passa para.** CL-13 Fluxo de Aprovação, CM-05 Plano de Resposta a Crises.

### SS-15 Revisão da Estratégia

**Para que serve.** Revisa o trimestre e diz o que manter, mudar e parar.

**Quando usar.** No fim de cada trimestre.

**O que colar.** O arquivo de Contexto da Marca. Resultados do trimestre e o plano.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill SS-15, Revisão da Estratégia.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill revisa o
trimestre e diz o que manter, mudar e parar.
Use apenas o meu arquivo de Contexto da Marca e o material abaixo. Se
faltar algum fato de que você precisa, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, valores ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca afirme que
publicou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões.

Responda com:
1. Listas de Manter, Mudar e Parar, e três decisões.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (SS-08,
   AR-15), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: resultados do trimestre e o plano.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: revisa o trimestre e diz o que manter, mudar e parar.
4. Preencha a saída: listas de Manter, Mudar e Parar, e três decisões.
5. Faça as três verificações e passe o resultado para SS-08, AR-15.

**Modelo de saída.** Listas de Manter, Mudar e Parar, e três decisões. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais resultados do trimestre e o plano. Saída: listas de Manter, Mudar e Parar, e três decisões, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e resultados do trimestre e o plano.

**Passa para.** SS-08 Plano Social Trimestral, AR-15 Roadmap Social.
