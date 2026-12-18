## Editorial e Planejamento

Transforma a estratégia em calendário, briefings e uma produção constante.

### ED-01 Calendário Editorial

**Para que serve.** Monta um calendário mensal a partir de pilares, datas e formatos.

**Quando usar.** No início de cada mês.

**O que colar.** O arquivo de Brand Context. Pilares, datas importantes e frequência de postagem.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill ED-01, Editorial Calendar.
Leia primeiro o meu arquivo de Brand Context. Esta skill monta um
calendário mensal a partir de pilares, datas e formatos.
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
1. Tabela: Data, Plataforma, Pilar, Formato, Tema, Responsável.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre ED-02, ED-03 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: pilares, datas importantes e frequência de postagem.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill monta um calendário mensal a partir de pilares, datas e formatos.
4. Preencha a saída: tabela: Data, Plataforma, Pilar, Formato, Tema, Responsável.
5. Faça as três verificações e passe o resultado para ED-02, ED-03.

**Modelo de saída.** Tabela: Data, Plataforma, Pilar, Formato, Tema, Responsável. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais pilares, datas importantes e frequência de postagem, tudo referente à Forkcast. Saída: tabela: Data, Plataforma, Pilar, Formato, Tema, Responsável, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e pilares, datas importantes e frequência de postagem.

**Passa para.** ED-02 Plano Semanal de Conteúdo, ED-03 Briefing de Conteúdo.

### ED-02 Plano Semanal de Conteúdo

**Para que serve.** Transforma o calendário nos posts e tarefas desta semana.

**Quando usar.** Toda segunda-feira.

**O que colar.** O arquivo de Brand Context. O calendário e os resultados da semana passada.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill ED-02, Weekly Content Plan.
Leia primeiro o meu arquivo de Brand Context. Esta skill transforma o
calendário nos posts e tarefas desta semana.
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
1. Tabela: Dia, Post, Formato, Responsável, Prazo, Status.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre SV-01, ED-03 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: o calendário e os resultados da semana passada.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill transforma o calendário nos posts e tarefas desta semana.
4. Preencha a saída: tabela: Dia, Post, Formato, Responsável, Prazo, Status.
5. Faça as três verificações e passe o resultado para SV-01, ED-03.

**Modelo de saída.** Tabela: Dia, Post, Formato, Responsável, Prazo, Status. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais o calendário e os resultados da semana passada, tudo referente à Forkcast. Saída: tabela: Dia, Post, Formato, Responsável, Prazo, Status, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e o calendário e os resultados da semana passada.

**Passa para.** SV-01 Banco de Hooks, ED-03 Briefing de Conteúdo.

### ED-03 Briefing de Conteúdo

**Para que serve.** Escreve um briefing a partir do qual redator, editor ou creator conseguem trabalhar.

**Quando usar.** Antes de produzir qualquer peça.

**O que colar.** O arquivo de Brand Context. Tema, pilar, formato e objetivo.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill ED-03, Content Brief.
Leia primeiro o meu arquivo de Brand Context. Esta skill escreve um
briefing a partir do qual redator, editor ou creator conseguem
trabalhar.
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
1. Briefing: Objetivo, Audiência, Mensagem principal, Hook, Estrutura,
   Prova, CTA, Prazo.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre SV-03, WR-01, CU-05
   rodar em seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: tema, pilar, formato e objetivo.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill escreve um briefing a partir do qual redator, editor ou creator conseguem trabalhar.
4. Preencha a saída: briefing: Objetivo, Audiência, Mensagem principal, Hook, Estrutura, Prova, CTA, Prazo.
5. Faça as três verificações e passe o resultado para SV-03, WR-01, CU-05.

**Modelo de saída.** Briefing: Objetivo, Audiência, Mensagem principal, Hook, Estrutura, Prova, CTA, Prazo. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais tema, pilar, formato e objetivo, tudo referente à Forkcast. Saída: briefing: Objetivo, Audiência, Mensagem principal, Hook, Estrutura, Prova, CTA, Prazo, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e tema, pilar, formato e objetivo.

**Passa para.** SV-03 Roteirista de Vídeo Curto, WR-01 Redator de Posts de Blog, CU-05 Briefing de Creator.

### ED-04 Gerador de Ideias

**Para que serve.** Gera 30 ideias de post entre pilares e formatos.

**Quando usar.** Quando o banco de ideias está acabando.

**O que colar.** O arquivo de Brand Context. Pilares e universo de temas.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill ED-04, Idea Generator.
Leia primeiro o meu arquivo de Brand Context. Esta skill gera 30
ideias de post entre pilares e formatos.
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
1. Tabela: Ideia, Pilar, Formato, Frase de hook.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre ED-05, ED-11 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: pilares e universo de temas.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill gera 30 ideias de post entre pilares e formatos.
4. Preencha a saída: tabela: Ideia, Pilar, Formato, Frase de hook.
5. Faça as três verificações e passe o resultado para ED-05, ED-11.

**Modelo de saída.** Tabela: Ideia, Pilar, Formato, Frase de hook. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais pilares e universo de temas, tudo referente à Forkcast. Saída: tabela: Ideia, Pilar, Formato, Frase de hook, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e pilares e universo de temas.

**Passa para.** ED-05 Nota para Ideias, ED-11 Backlog de Conteúdo.

### ED-05 Nota para Ideias

**Para que serve.** Dá nota às ideias por aderência à audiência, facilidade e ligação com o produto.

**Quando usar.** Antes de as ideias entrarem no calendário.

**O que colar.** O arquivo de Brand Context. Uma lista de ideias.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill ED-05, Idea Scorer.
Leia primeiro o meu arquivo de Brand Context. Esta skill dá nota às
ideias por aderência à audiência, facilidade e ligação com o produto.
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
1. Tabela: Ideia, Aderência de 1 a 5, Facilidade de 1 a 5, Ligação com
   o produto de 1 a 5, Total, Veredito.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre ED-01, ED-11 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: uma lista de ideias.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill dá nota às ideias por aderência à audiência, facilidade e ligação com o produto.
4. Preencha a saída: tabela: Ideia, Aderência de 1 a 5, Facilidade de 1 a 5, Ligação com o produto de 1 a 5, Total, Veredito.
5. Faça as três verificações e passe o resultado para ED-01, ED-11.

**Modelo de saída.** Tabela: Ideia, Aderência de 1 a 5, Facilidade de 1 a 5, Ligação com o produto de 1 a 5, Total, Veredito. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais uma lista de ideias, tudo referente à Forkcast. Saída: tabela: Ideia, Aderência de 1 a 5, Facilidade de 1 a 5, Ligação com o produto de 1 a 5, Total, Veredito, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e uma lista de ideias.

**Passa para.** ED-01 Calendário Editorial, ED-11 Backlog de Conteúdo.

### ED-06 Planejador de Séries

**Para que serve.** Planeja uma série recorrente com um formato e uma promessa clara.

**Quando usar.** Quando uma ideia de post funciona e pode se repetir.

**O que colar.** O arquivo de Brand Context. O post vencedor e o pilar dele.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill ED-06, Series Planner.
Leia primeiro o meu arquivo de Brand Context. Esta skill planeja uma
série recorrente com um formato e uma promessa clara.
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
1. Nome da série, promessa, formato, 10 títulos de episódio, cadência.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre SV-03, ED-01 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: o post vencedor e o pilar dele.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill planeja uma série recorrente com um formato e uma promessa clara.
4. Preencha a saída: nome da série, promessa, formato, 10 títulos de episódio, cadência.
5. Faça as três verificações e passe o resultado para SV-03, ED-01.

**Modelo de saída.** Nome da série, promessa, formato, 10 títulos de episódio, cadência. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais o post vencedor e o pilar dele, tudo referente à Forkcast. Saída: nome da série, promessa, formato, 10 títulos de episódio, cadência, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e o post vencedor e o pilar dele.

**Passa para.** SV-03 Roteirista de Vídeo Curto, ED-01 Calendário Editorial.

### ED-07 Planejador de Campanhas

**Para que serve.** Planeja uma ofensiva de conteúdo de várias semanas em torno de um objetivo.

**Quando usar.** Antes de um lançamento, uma oferta ou uma data sazonal.

**O que colar.** O arquivo de Brand Context. Objetivo, datas, oferta e canais.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill ED-07, Campaign Planner.
Leia primeiro o meu arquivo de Brand Context. Esta skill planeja uma
ofensiva de conteúdo de várias semanas em torno de um objetivo.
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
1. Tabela: Semana, Tema, Peça principal, Posts de apoio, CTA.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre ED-08, DR-07 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: objetivo, datas, oferta e canais.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill planeja uma ofensiva de conteúdo de várias semanas em torno de um objetivo.
4. Preencha a saída: tabela: Semana, Tema, Peça principal, Posts de apoio, CTA.
5. Faça as três verificações e passe o resultado para ED-08, DR-07.

**Modelo de saída.** Tabela: Semana, Tema, Peça principal, Posts de apoio, CTA. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais objetivo, datas, oferta e canais, tudo referente à Forkcast. Saída: tabela: Semana, Tema, Peça principal, Posts de apoio, CTA, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e objetivo, datas, oferta e canais.

**Passa para.** ED-08 Plano de Conteúdo de Lançamento, DR-07 Plano de Publicação Cruzada.

### ED-08 Plano de Conteúdo de Lançamento

**Para que serve.** Planeja o conteúdo das quatro semanas em torno de um lançamento.

**Quando usar.** Seis semanas antes de um lançamento.

**O que colar.** O arquivo de Brand Context. Data de lançamento, fatos do produto e audiência.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill ED-08, Launch Content Plan.
Leia primeiro o meu arquivo de Brand Context. Esta skill planeja o
conteúdo das quatro semanas em torno de um lançamento.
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
1. Tabela: Dia, Fase, Post, Formato, Responsável.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre SV-03, CU-05 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: data de lançamento, fatos do produto e audiência.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill planeja o conteúdo das quatro semanas em torno de um lançamento.
4. Preencha a saída: tabela: Dia, Fase, Post, Formato, Responsável.
5. Faça as três verificações e passe o resultado para SV-03, CU-05.

**Modelo de saída.** Tabela: Dia, Fase, Post, Formato, Responsável. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais data de lançamento, fatos do produto e audiência, tudo referente à Forkcast. Saída: tabela: Dia, Fase, Post, Formato, Responsável, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e data de lançamento, fatos do produto e audiência.

**Passa para.** SV-03 Roteirista de Vídeo Curto, CU-05 Briefing de Creator.

### ED-09 Calendário Sazonal

**Para que serve.** Mapeia o ano de estações, feriados e momentos da audiência.

**Quando usar.** Uma vez por ano e a cada trimestre.

**O que colar.** O arquivo de Brand Context. Os mercados que você atende e resultados sazonais anteriores.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill ED-09, Seasonal Calendar.
Leia primeiro o meu arquivo de Brand Context. Esta skill mapeia o ano
de estações, feriados e momentos da audiência.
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
1. Tabela: Mês, Momento, Ligação com o pilar, Ideia, Antecedência.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre ED-01, ED-07 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: os mercados que você atende e resultados sazonais anteriores.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill mapeia o ano de estações, feriados e momentos da audiência.
4. Preencha a saída: tabela: Mês, Momento, Ligação com o pilar, Ideia, Antecedência.
5. Faça as três verificações e passe o resultado para ED-01, ED-07.

**Modelo de saída.** Tabela: Mês, Momento, Ligação com o pilar, Ideia, Antecedência. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais os mercados que você atende e resultados sazonais anteriores, tudo referente à Forkcast. Saída: tabela: Mês, Momento, Ligação com o pilar, Ideia, Antecedência, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e os mercados que você atende e resultados sazonais anteriores.

**Passa para.** ED-01 Calendário Editorial, ED-07 Planejador de Campanhas.

### ED-10 Checagem de Newsjacking

**Para que serve.** Decide se vale postar sobre um fato do noticiário e como.

**Quando usar.** Quando surge uma notícia ou tendência.

**O que colar.** O arquivo de Brand Context. A notícia e os guardrails da sua marca.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill ED-10, Newsjacking Check.
Leia primeiro o meu arquivo de Brand Context. Esta skill decide se
vale postar sobre um fato do noticiário e como.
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
1. Veredito: Postar ou Ignorar, nível de risco, um ângulo de rascunho.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre SV-09, BV-09 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: a notícia e os guardrails da sua marca.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill decide se vale postar sobre um fato do noticiário e como.
4. Preencha a saída: veredito: Postar ou Ignorar, nível de risco, um ângulo de rascunho.
5. Faça as três verificações e passe o resultado para SV-09, BV-09.

**Modelo de saída.** Veredito: Postar ou Ignorar, nível de risco, um ângulo de rascunho. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais a notícia e os guardrails da sua marca, tudo referente à Forkcast. Saída: veredito: Postar ou Ignorar, nível de risco, um ângulo de rascunho, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e a notícia e os guardrails da sua marca.

**Passa para.** SV-09 Checagem de Aderência a Tendências, BV-09 Limites da Marca.

### ED-11 Backlog de Conteúdo

**Para que serve.** Mantém uma lista priorizada de ideias aprovadas prontas para produzir.

**Quando usar.** Toda semana.

**O que colar.** O arquivo de Brand Context. Ideias novas e as notas delas.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill ED-11, Content Backlog.
Leia primeiro o meu arquivo de Brand Context. Esta skill mantém uma
lista priorizada de ideias aprovadas prontas para produzir.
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
1. Tabela: Posição, Ideia, Formato, Pronta para produzir, Observações.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre ED-02, ED-03 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: ideias novas e as notas delas.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill mantém uma lista priorizada de ideias aprovadas prontas para produzir.
4. Preencha a saída: tabela: Posição, Ideia, Formato, Pronta para produzir, Observações.
5. Faça as três verificações e passe o resultado para ED-02, ED-03.

**Modelo de saída.** Tabela: Posição, Ideia, Formato, Pronta para produzir, Observações. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais ideias novas e as notas delas, tudo referente à Forkcast. Saída: tabela: Posição, Ideia, Formato, Pronta para produzir, Observações, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e ideias novas e as notas delas.

**Passa para.** ED-02 Plano Semanal de Conteúdo, ED-03 Briefing de Conteúdo.

### ED-12 Semanas Temáticas

**Para que serve.** Planeja semanas construídas em torno de um tema em vários formatos.

**Quando usar.** Quando o calendário não tem foco.

**O que colar.** O arquivo de Brand Context. Pilares e datas.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill ED-12, Theme Weeks.
Leia primeiro o meu arquivo de Brand Context. Esta skill planeja
semanas construídas em torno de um tema em vários formatos.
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
1. Tabela: Semana, Tema, Cinco posts, Formatos.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre ED-01, DR-01 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: pilares e datas.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill planeja semanas construídas em torno de um tema em vários formatos.
4. Preencha a saída: tabela: Semana, Tema, Cinco posts, Formatos.
5. Faça as três verificações e passe o resultado para ED-01, DR-01.

**Modelo de saída.** Tabela: Semana, Tema, Cinco posts, Formatos. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais pilares e datas, tudo referente à Forkcast. Saída: tabela: Semana, Tema, Cinco posts, Formatos, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e pilares e datas.

**Passa para.** ED-01 Calendário Editorial, DR-01 Uma Peça em Todo Lugar.

### ED-13 Fluxo de Aprovação

**Para que serve.** Define quem revisa o quê e até quando antes de postar.

**Quando usar.** Quando os posts atrasam ou saem sem revisão.

**O que colar.** O arquivo de Brand Context. Nomes e funções do time.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill ED-13, Approval Workflow.
Leia primeiro o meu arquivo de Brand Context. Esta skill define quem
revisa o quê e até quando antes de postar.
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
1. Tabela: Etapa, Quem, O que confere, Prazo.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre ED-14, BV-10 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: nomes e funções do time.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill define quem revisa o quê e até quando antes de postar.
4. Preencha a saída: tabela: Etapa, Quem, O que confere, Prazo.
5. Faça as três verificações e passe o resultado para ED-14, BV-10.

**Modelo de saída.** Tabela: Etapa, Quem, O que confere, Prazo. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais nomes e funções do time, tudo referente à Forkcast. Saída: tabela: Etapa, Quem, O que confere, Prazo, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e nomes e funções do time.

**Passa para.** ED-14 Padrões Editoriais, BV-10 Verificador de Alegações.

### ED-14 Padrões Editoriais

**Para que serve.** Escreve o padrão de qualidade que toda peça precisa atingir.

**Quando usar.** Quando a qualidade varia entre as pessoas do time.

**O que colar.** O arquivo de Brand Context. Voz da marca e erros do passado.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill ED-14, Editorial Standards.
Leia primeiro o meu arquivo de Brand Context. Esta skill escreve o
padrão de qualidade que toda peça precisa atingir.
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
1. Dez padrões, cada um com um exemplo que passa e um que reprova.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre ED-15, BV-03 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: voz da marca e erros do passado.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill escreve o padrão de qualidade que toda peça precisa atingir.
4. Preencha a saída: dez padrões, cada um com um exemplo que passa e um que reprova.
5. Faça as três verificações e passe o resultado para ED-15, BV-03.

**Modelo de saída.** Dez padrões, cada um com um exemplo que passa e um que reprova. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais voz da marca e erros do passado, tudo referente à Forkcast. Saída: dez padrões, cada um com um exemplo que passa e um que reprova, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e voz da marca e erros do passado.

**Passa para.** ED-15 Guia de Estilo, BV-03 Verificador de Tom.

### ED-15 Guia de Estilo

**Para que serve.** Define regras de ortografia, formatação, nomes e números.

**Quando usar.** Quando o texto fica diferente de um canal para outro.

**O que colar.** O arquivo de Brand Context. Voz da marca e amostras do texto atual.

**O prompt para o Claude.**

```txt
Você é o meu Head of Content. Skill ED-15, Style Guide.
Leia primeiro o meu arquivo de Brand Context. Esta skill define regras
de ortografia, formatação, nomes e números.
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
1. Regras de estilo agrupadas em Palavras, Números, Formatação, Nomes.
2. Uma linha com o título Faltando: fatos que ainda precisam ser levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual entre BV-03, WR-14 rodar em
   seguida, e por quê.

Cole suas entradas abaixo desta linha:
```

**Passos.**

1. Leia o arquivo de Brand Context e as entradas: voz da marca e amostras do texto atual.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: a skill define regras de ortografia, formatação, nomes e números.
4. Preencha a saída: regras de estilo agrupadas em Palavras, Números, Formatação, Nomes.
5. Faça as três verificações e passe o resultado para BV-03, WR-14.

**Modelo de saída.** Regras de estilo agrupadas em Palavras, Números, Formatação, Nomes. Depois Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Brand Context da Forkcast mais voz da marca e amostras do texto atual, tudo referente à Forkcast. Saída: regras de estilo agrupadas em Palavras, Números, Formatação, Nomes, com o conteúdo da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Cada linha se apoia no arquivo de Brand Context ou nas suas entradas, sem nada inventado.
2. Cada número é seu ou está marcado como Exemplo. Nenhuma promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa sair.

**Se faltar informação.** Ela pede o arquivo de Brand Context e voz da marca e amostras do texto atual.

**Passa para.** BV-03 Verificador de Tom, WR-14 Editor de Linha.
