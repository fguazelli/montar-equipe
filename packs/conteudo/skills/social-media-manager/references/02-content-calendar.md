## Calendário de Conteúdo

Transforma o plano em calendário, briefings e um fluxo constante de posts.

### CL-01 Calendário Mensal

**Para que serve.** Monta um calendário mensal de postagens.

**Quando usar.** No início de cada mês.

**O que colar.** O arquivo de Contexto da Marca. Pilares, datas e plano de frequência.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill CL-01, Calendário Mensal.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill monta um
calendário mensal de postagens.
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
1. Tabela: Data, Plataforma, Pilar, Formato, Tema, Responsável.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida
   (CL-02), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: pilares, datas e plano de frequência.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: monta um calendário mensal de postagens.
4. Preencha a saída: tabela: Data, Plataforma, Pilar, Formato, Tema, Responsável.
5. Faça as três verificações e passe o resultado para CL-02.

**Modelo de saída.** Tabela: Data, Plataforma, Pilar, Formato, Tema, Responsável. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais pilares, datas e plano de frequência. Saída: tabela: Data, Plataforma, Pilar, Formato, Tema, Responsável, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e pilares, datas e plano de frequência.

**Passa para.** CL-02 Plano Semanal de Conteúdo.

### CL-02 Plano Semanal de Conteúdo

**Para que serve.** Transforma o calendário nos posts desta semana.

**Quando usar.** Toda segunda-feira.

**O que colar.** O arquivo de Contexto da Marca. Calendário e resultados da semana passada.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill CL-02, Plano Semanal de
Conteúdo.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill
transforma o calendário nos posts desta semana.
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
1. Tabela: Dia, Plataforma, Post, Responsável, Prazo, Status.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (CW-02,
   CL-10), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: calendário e resultados da semana passada.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: transforma o calendário nos posts desta semana.
4. Preencha a saída: tabela: Dia, Plataforma, Post, Responsável, Prazo, Status.
5. Faça as três verificações e passe o resultado para CW-02, CL-10.

**Modelo de saída.** Tabela: Dia, Plataforma, Post, Responsável, Prazo, Status. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais calendário e resultados da semana passada. Saída: tabela: Dia, Plataforma, Post, Responsável, Prazo, Status, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e calendário e resultados da semana passada.

**Passa para.** CW-02 Banco de Hooks, CL-10 Briefing de Conteúdo.

### CL-03 Gerador de Ideias

**Para que serve.** Produz 30 ideias de posts entre pilares e plataformas.

**Quando usar.** Quando o banco de ideias está acabando.

**O que colar.** O arquivo de Contexto da Marca. Pilares e perfil de público.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill CL-03, Gerador de Ideias.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill produz 30
ideias de posts entre pilares e plataformas.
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
1. Tabela: Ideia, Pilar, Plataforma, Formato, Frase de hook.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida
   (CL-04), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: pilares e perfil de público.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: produz 30 ideias de posts entre pilares e plataformas.
4. Preencha a saída: tabela: Ideia, Pilar, Plataforma, Formato, Frase de hook.
5. Faça as três verificações e passe o resultado para CL-04.

**Modelo de saída.** Tabela: Ideia, Pilar, Plataforma, Formato, Frase de hook. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais pilares e perfil de público. Saída: tabela: Ideia, Pilar, Plataforma, Formato, Frase de hook, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e pilares e perfil de público.

**Passa para.** CL-04 Pontuador de Ideias.

### CL-04 Pontuador de Ideias

**Para que serve.** Pontua ideias por aderência, facilidade e ligação com o produto.

**Quando usar.** Antes de as ideias entrarem no calendário.

**O que colar.** O arquivo de Contexto da Marca. Uma lista de ideias.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill CL-04, Pontuador de Ideias.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill pontua
ideias por aderência, facilidade e ligação com o produto.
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
1. Tabela: Ideia, Aderência de 1 a 5, Facilidade de 1 a 5, Ligação com
   o produto de 1 a 5, Total, Veredito.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida
   (CL-11), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: uma lista de ideias.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: pontua ideias por aderência, facilidade e ligação com o produto.
4. Preencha a saída: tabela: Ideia, Aderência de 1 a 5, Facilidade de 1 a 5, Ligação com o produto de 1 a 5, Total, Veredito.
5. Faça as três verificações e passe o resultado para CL-11.

**Modelo de saída.** Tabela: Ideia, Aderência de 1 a 5, Facilidade de 1 a 5, Ligação com o produto de 1 a 5, Total, Veredito. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais uma lista de ideias. Saída: tabela: Ideia, Aderência de 1 a 5, Facilidade de 1 a 5, Ligação com o produto de 1 a 5, Total, Veredito, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e uma lista de ideias.

**Passa para.** CL-11 Banco de Conteúdo.

### CL-05 Planejador de Séries de Conteúdo

**Para que serve.** Planeja uma série recorrente com uma promessa e um formato.

**Quando usar.** Quando um post funciona e pode se repetir.

**O que colar.** O arquivo de Contexto da Marca. O post vencedor.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill CL-05, Planejador de Séries de
Conteúdo.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill planeja
uma série recorrente com uma promessa e um formato.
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
1. Nome da série, promessa, formato, 10 títulos de episódios,
   cadência.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida
   (CL-01), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: o post vencedor.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeja uma série recorrente com uma promessa e um formato.
4. Preencha a saída: nome da série, promessa, formato, 10 títulos de episódios, cadência.
5. Faça as três verificações e passe o resultado para CL-01.

**Modelo de saída.** Nome da série, promessa, formato, 10 títulos de episódios, cadência. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o post vencedor. Saída: nome da série, promessa, formato, 10 títulos de episódios, cadência, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e o post vencedor.

**Passa para.** CL-01 Calendário Mensal.

### CL-06 Dias Temáticos

**Para que serve.** Define um tema para cada dia da semana.

**Quando usar.** Quando a semana está sem ritmo.

**O que colar.** O arquivo de Contexto da Marca. Pilares.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill CL-06, Dias Temáticos.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill define um
tema para cada dia da semana.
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
1. Tabela: Dia, Tema, Formato, Exemplo de post.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida
   (CL-02), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: pilares.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: define um tema para cada dia da semana.
4. Preencha a saída: tabela: Dia, Tema, Formato, Exemplo de post.
5. Faça as três verificações e passe o resultado para CL-02.

**Modelo de saída.** Tabela: Dia, Tema, Formato, Exemplo de post. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais pilares. Saída: tabela: Dia, Tema, Formato, Exemplo de post, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e pilares.

**Passa para.** CL-02 Plano Semanal de Conteúdo.

### CL-07 Calendário de Datas e Sazonalidade

**Para que serve.** Mapeia feriados e épocas do ano que valem um post.

**Quando usar.** A cada trimestre.

**O que colar.** O arquivo de Contexto da Marca. Mercados e resultados anteriores.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill CL-07, Calendário de Datas e
Sazonalidade.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill mapeia
feriados e épocas do ano que valem um post.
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
1. Tabela: Data, Momento, Aderência, Ideia, Antecedência.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida
   (CL-01), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: mercados e resultados anteriores.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: mapeia feriados e épocas do ano que valem um post.
4. Preencha a saída: tabela: Data, Momento, Aderência, Ideia, Antecedência.
5. Faça as três verificações e passe o resultado para CL-01.

**Modelo de saída.** Tabela: Data, Momento, Aderência, Ideia, Antecedência. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais mercados e resultados anteriores. Saída: tabela: Data, Momento, Aderência, Ideia, Antecedência, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e mercados e resultados anteriores.

**Passa para.** CL-01 Calendário Mensal.

### CL-08 Plano da Semana de Lançamento

**Para que serve.** Planeja os posts da semana em torno de um lançamento.

**Quando usar.** Três semanas antes de um lançamento.

**O que colar.** O arquivo de Contexto da Marca. Fatos do lançamento e a data.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill CL-08, Plano da Semana de
Lançamento.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill planeja
os posts da semana em torno de um lançamento.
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
1. Tabela: Dia, Plataforma, Post, Formato, Responsável.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida
   (CR-05), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: fatos do lançamento e a data.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeja os posts da semana em torno de um lançamento.
4. Preencha a saída: tabela: Dia, Plataforma, Post, Formato, Responsável.
5. Faça as três verificações e passe o resultado para CR-05.

**Modelo de saída.** Tabela: Dia, Plataforma, Post, Formato, Responsável. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais fatos do lançamento e a data. Saída: tabela: Dia, Plataforma, Post, Formato, Responsável, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e fatos do lançamento e a data.

**Passa para.** CR-05 Briefing de Creator.

### CL-09 Plano de Produção em Lote

**Para que serve.** Agrupa gravação e redação em sessões em lote.

**Quando usar.** Semanalmente ou mensalmente.

**O que colar.** O arquivo de Contexto da Marca. Os posts deste período.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill CL-09, Plano de Produção em
Lote.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill agrupa
gravação e redação em sessões em lote.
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
1. Tabela: Sessão, Posts produzidos, Local, Objetos de cena, Tempo.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (IG-03,
   TT-03), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: os posts deste período.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: agrupa gravação e redação em sessões em lote.
4. Preencha a saída: tabela: Sessão, Posts produzidos, Local, Objetos de cena, Tempo.
5. Faça as três verificações e passe o resultado para IG-03, TT-03.

**Modelo de saída.** Tabela: Sessão, Posts produzidos, Local, Objetos de cena, Tempo. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os posts deste período. Saída: tabela: Sessão, Posts produzidos, Local, Objetos de cena, Tempo, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e os posts deste período.

**Passa para.** IG-03 Roteirista de Reels, TT-03 Roteirista de TikTok.

### CL-10 Briefing de Conteúdo

**Para que serve.** Escreve um briefing para um post ou vídeo.

**Quando usar.** Antes de qualquer post ser produzido.

**O que colar.** O arquivo de Contexto da Marca. Tema, pilar, plataforma, objetivo.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill CL-10, Briefing de Conteúdo.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill escreve
um briefing para um post ou vídeo.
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
1. Briefing: Objetivo, Hook, Mensagem principal, Formato, Chamada para
   ação, Prazo.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida (IG-03,
   TT-03), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: tema, pilar, plataforma, objetivo.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: escreve um briefing para um post ou vídeo.
4. Preencha a saída: briefing: Objetivo, Hook, Mensagem principal, Formato, Chamada para ação, Prazo.
5. Faça as três verificações e passe o resultado para IG-03, TT-03.

**Modelo de saída.** Briefing: Objetivo, Hook, Mensagem principal, Formato, Chamada para ação, Prazo. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais tema, pilar, plataforma, objetivo. Saída: briefing: Objetivo, Hook, Mensagem principal, Formato, Chamada para ação, Prazo, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e tema, pilar, plataforma, objetivo.

**Passa para.** IG-03 Roteirista de Reels, TT-03 Roteirista de TikTok.

### CL-11 Banco de Conteúdo

**Para que serve.** Mantém uma lista priorizada de ideias aprovadas.

**Quando usar.** Semanalmente.

**O que colar.** O arquivo de Contexto da Marca. Ideias com pontuação.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill CL-11, Banco de Conteúdo.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill mantém
uma lista priorizada de ideias aprovadas.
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
1. Tabela: Posição, Ideia, Plataforma, Pronta para produzir.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida
   (CL-02), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: ideias com pontuação.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: mantém uma lista priorizada de ideias aprovadas.
4. Preencha a saída: tabela: Posição, Ideia, Plataforma, Pronta para produzir.
5. Faça as três verificações e passe o resultado para CL-02.

**Modelo de saída.** Tabela: Posição, Ideia, Plataforma, Pronta para produzir. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais ideias com pontuação. Saída: tabela: Posição, Ideia, Plataforma, Pronta para produzir, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e ideias com pontuação.

**Passa para.** CL-02 Plano Semanal de Conteúdo.

### CL-12 Plano de Reaproveitamento

**Para que serve.** Planeja como cada post é reutilizado em outras plataformas.

**Quando usar.** Semanalmente.

**O que colar.** O arquivo de Contexto da Marca. Os posts desta semana.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill CL-12, Plano de
Reaproveitamento.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill planeja
como cada post é reutilizado em outras plataformas.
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
1. Tabela: Post original, Novo formato, Plataforma, Data.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida
   (YF-15), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: os posts desta semana.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: planeja como cada post é reutilizado em outras plataformas.
4. Preencha a saída: tabela: Post original, Novo formato, Plataforma, Data.
5. Faça as três verificações e passe o resultado para YF-15.

**Modelo de saída.** Tabela: Post original, Novo formato, Plataforma, Data. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais os posts desta semana. Saída: tabela: Post original, Novo formato, Plataforma, Data, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e os posts desta semana.

**Passa para.** YF-15 Adaptador Multiplataforma.

### CL-13 Fluxo de Aprovação

**Para que serve.** Define quem confere os posts e até quando.

**Quando usar.** Quando posts atrasam ou saem sem conferência.

**O que colar.** O arquivo de Contexto da Marca. Papéis da equipe.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill CL-13, Fluxo de Aprovação.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill define
quem confere os posts e até quando.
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
1. Tabela: Etapa, Quem, O que confere, Prazo.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida
   (CW-14), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: papéis da equipe.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: define quem confere os posts e até quando.
4. Preencha a saída: tabela: Etapa, Quem, O que confere, Prazo.
5. Faça as três verificações e passe o resultado para CW-14.

**Modelo de saída.** Tabela: Etapa, Quem, O que confere, Prazo. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais papéis da equipe. Saída: tabela: Etapa, Quem, O que confere, Prazo, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e papéis da equipe.

**Passa para.** CW-14 Verificador de Alegações.

### CL-14 Checklist de Materiais

**Para que serve.** Lista todos os materiais de que um post precisa antes de ir ao ar.

**Quando usar.** Antes de agendar.

**O que colar.** O arquivo de Contexto da Marca. O plano do post.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill CL-14, Checklist de Materiais.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill lista
todos os materiais de que um post precisa antes de ir ao ar.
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
1. Checklist: Texto, Visual, Tamanhos, Texto alternativo, Link,
   Aprovação.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida
   (CW-15), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: o plano do post.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: lista todos os materiais de que um post precisa antes de ir ao ar.
4. Preencha a saída: checklist: Texto, Visual, Tamanhos, Texto alternativo, Link, Aprovação.
5. Faça as três verificações e passe o resultado para CW-15.

**Modelo de saída.** Checklist: Texto, Visual, Tamanhos, Texto alternativo, Link, Aprovação. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais o plano do post. Saída: checklist: Texto, Visual, Tamanhos, Texto alternativo, Link, Aprovação, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e o plano do post.

**Passa para.** CW-15 Revisão de Legendas.

### CL-15 Revisão do Calendário

**Para que serve.** Revisa o último mês do calendário.

**Quando usar.** Mensalmente.

**O que colar.** O arquivo de Contexto da Marca. Calendário e resultados.

**O prompt do Claude.**

```txt
Você é meu Social Media Manager. Skill CL-15, Revisão do Calendário.
Leia primeiro o meu arquivo de Contexto da Marca. Esta skill revisa o
último mês do calendário.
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
1. Relatório: Publicado, Perdido, Por quê, Mudanças.
2. Uma linha com o título Faltando: fatos que ainda precisam ser
   levantados.
3. Uma linha com o título A pessoa decide: o que só eu decido.
4. Uma linha com o título Próximo: qual skill rodar em seguida
   (AR-10), e por quê.

Cole os seus materiais abaixo desta linha:
```

**Passo a passo.**

1. Leia o arquivo de Contexto da Marca e os materiais: calendário e resultados.
2. Liste os fatos de que o trabalho precisa. Peça os que estiverem faltando.
3. Faça o trabalho: revisa o último mês do calendário.
4. Preencha a saída: relatório: Publicado, Perdido, Por quê, Mudanças.
5. Faça as três verificações e passe o resultado para AR-10.

**Modelo de saída.** Relatório: Publicado, Perdido, Por quê, Mudanças. Depois, Faltando, A pessoa decide e Próximo.

**Exemplo prático (marca de exemplo: Forkcast, fictícia).** Entrada: o arquivo de Contexto da Marca da Forkcast mais calendário e resultados. Saída: relatório: Publicado, Perdido, Por quê, Mudanças, com os dados da Forkcast, todo número marcado como Exemplo e toda linha não testada marcada como teste.

**Verificações.**

1. Toda linha se apoia no arquivo de Contexto da Marca ou nos seus materiais, sem nada inventado.
2. Todo número é seu ou está marcado como Exemplo. Sem promessa de visualizações, seguidores ou vendas.
3. Uma pessoa leu e aprovou antes de qualquer coisa ir ao ar.

**Se faltar informação.** Ele pede o arquivo de Contexto da Marca e calendário e resultados.

**Passa para.** AR-10 Revisão Mensal de Redes Sociais.
