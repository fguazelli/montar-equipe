## Estratégia de Conteúdo

Decide pelo que a marca é conhecida, onde ela posta e por quê.

### CS-01 Auditoria de Conteúdo

**Para que serve.** Dá nota a cada post antigo e mostra o que manter, corrigir e parar.

**Quando usar.** No início, ou quando os posts parecem aleatórios.

**O que colar.** O arquivo de Brand Context. Seus últimos 30 posts com visualizações, salvamentos e compartilhamentos.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill CS-01, Content Audit.
Leia primeiro o meu arquivo de Brand Context. Esta skill dá nota a
cada post antigo e mostra o que manter, corrigir e parar.
Use somente o meu arquivo de Brand Context e o material abaixo. Se
faltar algum fato de que você precise, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca diga que
postou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões. Sem exageros de marketing.

Responda com:
1. Tabela: Post, Formato, Resultado, Manter ou Corrigir ou Parar,
   Motivo.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre CS-04, AT-04 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: seus últimos 30 posts com visualizações, salvamentos e compartilhamentos.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill dá nota a cada post antigo e mostra o que manter, corrigir e parar.
4. Preencha a saída: tabela: Post, Formato, Resultado, Manter ou Corrigir ou Parar, Motivo.
5. Faça as três verificações e passe o resultado para CS-04, AT-04.

**Modelo de saída.** Tabela: Post, Formato, Resultado, Manter ou Corrigir ou Parar, Motivo. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais seus últimos 30 posts com visualizações, salvamentos e compartilhamentos, tudo referente à Forkcast. Saída: tabela: Post, Formato, Resultado, Manter ou Corrigir ou Parar, Motivo, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e seus últimos 30 posts com visualizações, salvamentos e compartilhamentos.

**Passa para.** CS-04 Pilares de Conteúdo, AT-04 Localizador de Formatos Vencedores.

### CS-02 Mapa de Público

**Para que serve.** Descreve para quem é o conteúdo, o que essas pessoas querem e onde passam o tempo.

**Quando usar.** Antes de qualquer plano, ou quando os resultados caem.

**O que colar.** O arquivo de Brand Context. Perguntas, avaliações e comentários de clientes.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill CS-02, Audience Map.
Leia primeiro o meu arquivo de Brand Context. Esta skill descreve para
quem é o conteúdo, o que essas pessoas querem e onde passam o tempo.
Use somente o meu arquivo de Brand Context e o material abaixo. Se
faltar algum fato de que você precise, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca diga que
postou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões. Sem exageros de marketing.

Responda com:
1. Tabela: Segmento, Quer, Teme, Plataformas, Palavras que usa.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre CS-04, CS-11 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: perguntas, avaliações e comentários de clientes.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill descreve para quem é o conteúdo, o que essas pessoas querem e onde passam o tempo.
4. Preencha a saída: tabela: Segmento, Quer, Teme, Plataformas, Palavras que usa.
5. Faça as três verificações e passe o resultado para CS-04, CS-11.

**Modelo de saída.** Tabela: Segmento, Quer, Teme, Plataformas, Palavras que usa. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais perguntas, avaliações e comentários de clientes, tudo referente à Forkcast. Saída: tabela: Segmento, Quer, Teme, Plataformas, Palavras que usa, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e perguntas, avaliações e comentários de clientes.

**Passa para.** CS-04 Pilares de Conteúdo, CS-11 Universo de Temas.

### CS-03 Missão de Conteúdo

**Para que serve.** Escreve uma frase sobre quem o conteúdo atende e o que muda para essas pessoas.

**Quando usar.** Quando o time não sabe dizer por que posta.

**O que colar.** O arquivo de Brand Context. Sua promessa de produto e o mapa de audiência.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill CS-03, Content Mission.
Leia primeiro o meu arquivo de Brand Context. Esta skill escreve uma
frase sobre quem o conteúdo atende e o que muda para essas pessoas.
Use somente o meu arquivo de Brand Context e o material abaixo. Se
faltar algum fato de que você precise, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca diga que
postou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões. Sem exageros de marketing.

Responda com:
1. Uma frase de missão e três testes que todo post precisa passar.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre CS-04, ED-14 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: sua promessa de produto e o mapa de audiência.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill escreve uma frase sobre quem o conteúdo atende e o que muda para essas pessoas.
4. Preencha a saída: uma frase de missão e três testes que todo post precisa passar.
5. Faça as três verificações e passe o resultado para CS-04, ED-14.

**Modelo de saída.** Uma frase de missão e três testes que todo post precisa passar. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais sua promessa de produto e o mapa de audiência, tudo referente à Forkcast. Saída: uma frase de missão e três testes que todo post precisa passar, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e sua promessa de produto e o mapa de audiência.

**Passa para.** CS-04 Pilares de Conteúdo, ED-14 Padrões Editoriais.

### CS-04 Pilares de Conteúdo

**Para que serve.** Escolhe os três a cinco temas pelos quais a marca será conhecida.

**Quando usar.** Ao começar a produzir conteúdo, quando os posts parecem aleatórios ou a cada trimestre.

**O que colar.** O arquivo de Brand Context. Seus 10 melhores e 10 piores posts e as principais perguntas de clientes.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill CS-04, Content Pillars.
Leia primeiro o meu arquivo de Brand Context. Esta skill escolhe os
três a cinco temas pelos quais a marca será conhecida.
Use somente o meu arquivo de Brand Context e o material abaixo. Se
faltar algum fato de que você precise, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca diga que
postou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões. Sem exageros de marketing.

Responda com:
1. Tabela: Pilar, Para quem é, Por que importa, 5 ideias de post,
   Ligação com o produto, Evidência.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre ED-01, SV-01, ED-06
   rodar em seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: seus 10 melhores e 10 piores posts e as principais perguntas de clientes.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill escolhe os três a cinco temas pelos quais a marca será conhecida.
4. Preencha a saída: tabela: Pilar, Para quem é, Por que importa, 5 ideias de post, Ligação com o produto, Evidência.
5. Faça as três verificações e passe o resultado para ED-01, SV-01, ED-06.

**Modelo de saída.** Tabela: Pilar, Para quem é, Por que importa, 5 ideias de post, Ligação com o produto, Evidência. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais seus 10 melhores e 10 piores posts e as principais perguntas de clientes, tudo referente à Forkcast. Saída: tabela: Pilar, Para quem é, Por que importa, 5 ideias de post, Ligação com o produto, Evidência, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e seus 10 melhores e 10 piores posts e as principais perguntas de clientes.

**Passa para.** ED-01 Calendário Editorial, SV-01 Banco de Hooks, ED-06 Planejador de Séries.

### CS-05 Estratégia de Canais

**Para que serve.** Escolhe as plataformas em que postar e a função de cada uma.

**Quando usar.** Quando a atenção está dividida entre plataformas demais.

**O que colar.** O arquivo de Brand Context. Plataformas atuais, número de seguidores e horas do time.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill CS-05, Channel Strategy.
Leia primeiro o meu arquivo de Brand Context. Esta skill escolhe as
plataformas em que postar e a função de cada uma.
Use somente o meu arquivo de Brand Context e o material abaixo. Se
faltar algum fato de que você precise, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca diga que
postou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões. Sem exageros de marketing.

Responda com:
1. Tabela: Plataforma, Função, Formato, Posts por semana, Manter ou
   Largar.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre ED-02, DR-07 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: plataformas atuais, número de seguidores e horas do time.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill escolhe as plataformas em que postar e a função de cada uma.
4. Preencha a saída: tabela: Plataforma, Função, Formato, Posts por semana, Manter ou Largar.
5. Faça as três verificações e passe o resultado para ED-02, DR-07.

**Modelo de saída.** Tabela: Plataforma, Função, Formato, Posts por semana, Manter ou Largar. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais plataformas atuais, número de seguidores e horas do time, tudo referente à Forkcast. Saída: tabela: Plataforma, Função, Formato, Posts por semana, Manter ou Largar, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e plataformas atuais, número de seguidores e horas do time.

**Passa para.** ED-02 Plano Semanal de Conteúdo, DR-07 Plano de Publicação Cruzada.

### CS-06 Raio-X do Conteúdo dos Concorrentes

**Para que serve.** Destrincha os formatos e temas de três concorrentes nomeados.

**Quando usar.** Antes de um novo trimestre ou de uma nova plataforma.

**O que colar.** O arquivo de Brand Context. Anotações sobre três contas concorrentes que você viu.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill CS-06, Competitor Content
Teardown.
Leia primeiro o meu arquivo de Brand Context. Esta skill destrincha os
formatos e temas de três concorrentes nomeados.
Use somente o meu arquivo de Brand Context e o material abaixo. Se
faltar algum fato de que você precise, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca diga que
postou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões. Sem exageros de marketing.

Responda com:
1. Tabela: Concorrente, Pilares, Formatos, Hooks, Lacunas que você
   pode ocupar.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre CS-04, SV-10 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: anotações sobre três contas concorrentes que você viu.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill destrincha os formatos e temas de três concorrentes nomeados.
4. Preencha a saída: tabela: Concorrente, Pilares, Formatos, Hooks, Lacunas que você pode ocupar.
5. Faça as três verificações e passe o resultado para CS-04, SV-10.

**Modelo de saída.** Tabela: Concorrente, Pilares, Formatos, Hooks, Lacunas que você pode ocupar. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais anotações sobre três contas concorrentes que você viu, tudo referente à Forkcast. Saída: tabela: Concorrente, Pilares, Formatos, Hooks, Lacunas que você pode ocupar, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e anotações sobre três contas concorrentes que você viu.

**Passa para.** CS-04 Pilares de Conteúdo, SV-10 Biblioteca de Formatos.

### CS-07 Checagem de Fit Conteúdo-Mercado

**Para que serve.** Testa se o conteúdo atrai as pessoas certas, e não só visualizações.

**Quando usar.** Quando as visualizações sobem mas as vendas ou os cadastros não.

**O que colar.** O arquivo de Brand Context. Resultados dos posts mais anotações de cadastros ou vendas.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill CS-07, Content-Market Fit Check.
Leia primeiro o meu arquivo de Brand Context. Esta skill testa se o
conteúdo atrai as pessoas certas, e não só visualizações.
Use somente o meu arquivo de Brand Context e o material abaixo. Se
faltar algum fato de que você precise, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca diga que
postou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões. Sem exageros de marketing.

Responda com:
1. Veredito: Aderente, Parcial ou Sem Aderência, com três motivos e
   uma mudança.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre CS-04, AT-05 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: resultados dos posts mais anotações de cadastros ou vendas.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill testa se o conteúdo atrai as pessoas certas, e não só visualizações.
4. Preencha a saída: veredito: Aderente, Parcial ou Sem Aderência, com três motivos e uma mudança.
5. Faça as três verificações e passe o resultado para CS-04, AT-05.

**Modelo de saída.** Veredito: Aderente, Parcial ou Sem Aderência, com três motivos e uma mudança. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais resultados dos posts mais anotações de cadastros ou vendas, tudo referente à Forkcast. Saída: veredito: Aderente, Parcial ou Sem Aderência, com três motivos e uma mudança, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e resultados dos posts mais anotações de cadastros ou vendas.

**Passa para.** CS-04 Pilares de Conteúdo, AT-05 Notas de Atribuição de Conteúdo.

### CS-08 Plano Trimestral de Conteúdo

**Para que serve.** Transforma pilares e metas em um plano de 13 semanas.

**Quando usar.** No início de cada trimestre.

**O que colar.** O arquivo de Brand Context. Pilares, meta do trimestre e datas importantes.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill CS-08, Quarterly Content Plan.
Leia primeiro o meu arquivo de Brand Context. Esta skill transforma
pilares e metas em um plano de 13 semanas.
Use somente o meu arquivo de Brand Context e o material abaixo. Se
faltar algum fato de que você precise, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca diga que
postou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões. Sem exageros de marketing.

Responda com:
1. Tabela: Semana, Pilar, Peça principal, Formatos, Meta.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre ED-01, CS-09 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: pilares, meta do trimestre e datas importantes.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill transforma pilares e metas em um plano de 13 semanas.
4. Preencha a saída: tabela: Semana, Pilar, Peça principal, Formatos, Meta.
5. Faça as três verificações e passe o resultado para ED-01, CS-09.

**Modelo de saída.** Tabela: Semana, Pilar, Peça principal, Formatos, Meta. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais pilares, meta do trimestre e datas importantes, tudo referente à Forkcast. Saída: tabela: Semana, Pilar, Peça principal, Formatos, Meta, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e pilares, meta do trimestre e datas importantes.

**Passa para.** ED-01 Calendário Editorial, CS-09 OKRs de Conteúdo.

### CS-09 OKRs de Conteúdo

**Para que serve.** Define três objetivos de conteúdo com resultados-chave mensuráveis.

**Quando usar.** No início de cada trimestre.

**O que colar.** O arquivo de Brand Context. Meta do trimestre e resultados do trimestre anterior.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill CS-09, Content OKRs.
Leia primeiro o meu arquivo de Brand Context. Esta skill define três
objetivos de conteúdo com resultados-chave mensuráveis.
Use somente o meu arquivo de Brand Context e o material abaixo. Se
faltar algum fato de que você precise, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca diga que
postou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões. Sem exageros de marketing.

Responda com:
1. Três objetivos, cada um com três resultados-chave e um responsável.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre AT-01, AT-06 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: meta do trimestre e resultados do trimestre anterior.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill define três objetivos de conteúdo com resultados-chave mensuráveis.
4. Preencha a saída: três objetivos, cada um com três resultados-chave e um responsável.
5. Faça as três verificações e passe o resultado para AT-01, AT-06.

**Modelo de saída.** Três objetivos, cada um com três resultados-chave e um responsável. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais meta do trimestre e resultados do trimestre anterior, tudo referente à Forkcast. Saída: três objetivos, cada um com três resultados-chave e um responsável, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e meta do trimestre e resultados do trimestre anterior.

**Passa para.** AT-01 Especificação de KPIs de Conteúdo, AT-06 Relatório Semanal de Conteúdo.

### CS-10 Orçamento de Conteúdo

**Para que serve.** Divide tempo e dinheiro entre formatos, creators e ferramentas.

**Quando usar.** Ao planejar gastos ou contratações.

**O que colar.** O arquivo de Brand Context. Orçamento mensal, horas do time e valores de creators.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill CS-10, Content Budget.
Leia primeiro o meu arquivo de Brand Context. Esta skill divide tempo
e dinheiro entre formatos, creators e ferramentas.
Use somente o meu arquivo de Brand Context e o material abaixo. Se
faltar algum fato de que você precise, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca diga que
postou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões. Sem exageros de marketing.

Responda com:
1. Tabela: Item, Valor mensal, Horas, Por quê.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre CU-08, AT-12 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: orçamento mensal, horas do time e valores de creators.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill divide tempo e dinheiro entre formatos, creators e ferramentas.
4. Preencha a saída: tabela: Item, Valor mensal, Horas, Por quê.
5. Faça as três verificações e passe o resultado para CU-08, AT-12.

**Modelo de saída.** Tabela: Item, Valor mensal, Horas, Por quê. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais orçamento mensal, horas do time e valores de creators, tudo referente à Forkcast. Saída: tabela: Item, Valor mensal, Horas, Por quê, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e orçamento mensal, horas do time e valores de creators.

**Passa para.** CU-08 Verificador de Cachê, AT-12 Briefing para Agência.

### CS-11 Universo de Temas

**Para que serve.** Lista todos os temas que interessam à audiência dentro de cada pilar.

**Quando usar.** Depois de definidos os pilares.

**O que colar.** O arquivo de Brand Context. Pilares e mapa de audiência.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill CS-11, Topic Universe.
Leia primeiro o meu arquivo de Brand Context. Esta skill lista todos
os temas que interessam à audiência dentro de cada pilar.
Use somente o meu arquivo de Brand Context e o material abaixo. Se
faltar algum fato de que você precise, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca diga que
postou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões. Sem exageros de marketing.

Responda com:
1. Tabela: Pilar, Tema, Pergunta que responde, Formato.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre ED-04, CS-12 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: pilares e mapa de audiência.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill lista todos os temas que interessam à audiência dentro de cada pilar.
4. Preencha a saída: tabela: Pilar, Tema, Pergunta que responde, Formato.
5. Faça as três verificações e passe o resultado para ED-04, CS-12.

**Modelo de saída.** Tabela: Pilar, Tema, Pergunta que responde, Formato. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais pilares e mapa de audiência, tudo referente à Forkcast. Saída: tabela: Pilar, Tema, Pergunta que responde, Formato, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e pilares e mapa de audiência.

**Passa para.** ED-04 Gerador de Ideias, CS-12 Mapa de Demanda de Busca.

### CS-12 Mapa de Demanda de Busca

**Para que serve.** Encontra as perguntas que as pessoas digitam na busca e na busca das redes sociais.

**Quando usar.** Antes de conteúdo longo ou vídeo guiado por busca.

**O que colar.** O arquivo de Brand Context. Termos de busca que você já viu e perguntas de clientes.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill CS-12, Search Demand Map.
Leia primeiro o meu arquivo de Brand Context. Esta skill encontra as
perguntas que as pessoas digitam na busca e na busca das redes
sociais.
Use somente o meu arquivo de Brand Context e o material abaixo. Se
faltar algum fato de que você precise, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca diga que
postou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões. Sem exageros de marketing.

Responda com:
1. Tabela: Pergunta, Plataforma, Pilar, Ideia de conteúdo.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre WR-02, SV-03 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: termos de busca que você já viu e perguntas de clientes.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill encontra as perguntas que as pessoas digitam na busca e na busca das redes sociais.
4. Preencha a saída: tabela: Pergunta, Plataforma, Pilar, Ideia de conteúdo.
5. Faça as três verificações e passe o resultado para WR-02, SV-03.

**Modelo de saída.** Tabela: Pergunta, Plataforma, Pilar, Ideia de conteúdo. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais termos de busca que você já viu e perguntas de clientes, tudo referente à Forkcast. Saída: tabela: Pergunta, Plataforma, Pilar, Ideia de conteúdo, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e termos de busca que você já viu e perguntas de clientes.

**Passa para.** WR-02 Briefing de Artigo de SEO, SV-03 Roteirista de Vídeo Curto.

### CS-13 Mapa do Funil de Conteúdo

**Para que serve.** Posiciona cada formato no primeiro contato, na consideração ou na decisão.

**Quando usar.** Quando o conteúdo traz visualizações mas nenhuma ação.

**O que colar.** O arquivo de Brand Context. Formatos em uso e o caminho de cadastro no produto.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill CS-13, Content Funnel Map.
Leia primeiro o meu arquivo de Brand Context. Esta skill posiciona
cada formato no primeiro contato, na consideração ou na decisão.
Use somente o meu arquivo de Brand Context e o material abaixo. Se
faltar algum fato de que você precise, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca diga que
postou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões. Sem exageros de marketing.

Responda com:
1. Tabela: Etapa, Objetivo, Formatos, CTA.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre ED-07, WR-05 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: formatos em uso e o caminho de cadastro no produto.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill posiciona cada formato no primeiro contato, na consideração ou na decisão.
4. Preencha a saída: tabela: Etapa, Objetivo, Formatos, CTA.
5. Faça as três verificações e passe o resultado para ED-07, WR-05.

**Modelo de saída.** Tabela: Etapa, Objetivo, Formatos, CTA. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais formatos em uso e o caminho de cadastro no produto, tudo referente à Forkcast. Saída: tabela: Etapa, Objetivo, Formatos, CTA, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e formatos em uso e o caminho de cadastro no produto.

**Passa para.** ED-07 Planejador de Campanhas, WR-05 Copy de Landing Page.

### CS-14 Estratégia de Distribuição

**Para que serve.** Define como cada peça será vista depois de publicada.

**Quando usar.** Quando bons posts têm pouco alcance.

**O que colar.** O arquivo de Brand Context. Canais, parceiros, newsletter e contas do time.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill CS-14, Distribution Strategy.
Leia primeiro o meu arquivo de Brand Context. Esta skill define como
cada peça será vista depois de publicada.
Use somente o meu arquivo de Brand Context e o material abaixo. Se
faltar algum fato de que você precise, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca diga que
postou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões. Sem exageros de marketing.

Responda com:
1. Tabela: Canal, Próprio ou Conquistado ou Pago, O que vai ali,
   Quando.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre DR-01, DR-07 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: canais, parceiros, newsletter e contas do time.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill define como cada peça será vista depois de publicada.
4. Preencha a saída: tabela: Canal, Próprio ou Conquistado ou Pago, O que vai ali, Quando.
5. Faça as três verificações e passe o resultado para DR-01, DR-07.

**Modelo de saída.** Tabela: Canal, Próprio ou Conquistado ou Pago, O que vai ali, Quando. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais canais, parceiros, newsletter e contas do time, tudo referente à Forkcast. Saída: tabela: Canal, Próprio ou Conquistado ou Pago, O que vai ali, Quando, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e canais, parceiros, newsletter e contas do time.

**Passa para.** DR-01 Uma Peça em Todo Lugar, DR-07 Plano de Publicação Cruzada.

### CS-15 Revisão da Estratégia

**Para que serve.** Revisa o trimestre e diz o que manter, mudar e parar.

**Quando usar.** No fim de cada trimestre.

**O que colar.** O arquivo de Brand Context. Resultados do trimestre e o plano trimestral.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill CS-15, Strategy Review.
Leia primeiro o meu arquivo de Brand Context. Esta skill revisa o
trimestre e diz o que manter, mudar e parar.
Use somente o meu arquivo de Brand Context e o material abaixo. Se
faltar algum fato de que você precise, peça antes de começar. Se eu
ainda não tiver dados, entregue uma versão que funcione sem eles e
diga o que começar a medir. Declare cada premissa em uma linha. Não
invente visualizações, seguidores, resultados, taxas ou dados. Nunca
prometa visualizações, seguidores, alcance ou vendas. Nunca diga que
postou, respondeu ou viu alguma conta. Mantenha separados os números
orgânicos e os pagos. Escreva frases simples, com menos de 25
palavras. Sem travessões. Sem exageros de marketing.

Responda com:
1. Listas de Manter, Mudar e Parar, e depois três decisões para o
   próximo trimestre.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre CS-08, AT-15 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: resultados do trimestre e o plano trimestral.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill revisa o trimestre e diz o que manter, mudar e parar.
4. Preencha a saída: listas de Manter, Mudar e Parar, e depois três decisões para o próximo trimestre.
5. Faça as três verificações e passe o resultado para CS-08, AT-15.

**Modelo de saída.** Listas de Manter, Mudar e Parar, e depois três decisões para o próximo trimestre. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais resultados do trimestre e o plano trimestral, tudo referente à Forkcast. Saída: listas de Manter, Mudar e Parar, e depois três decisões para o próximo trimestre, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e resultados do trimestre e o plano trimestral.

**Passa para.** CS-08 Plano Trimestral de Conteúdo, AT-15 Roadmap de Conteúdo.
