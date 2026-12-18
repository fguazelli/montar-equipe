---
name: ugc-influencer-video
description: O método completo da casa para escrever prompts de vídeo de influenciador de IA (Seedance 2.5 / Higgsfield) para conteúdo falso-UGC conduzido por personagem: clipes falados com voz travada, clipes de entrevista com entrevistador fora de quadro, b-roll mudo com texto por cima e prompts de continuação a partir do último frame, além de prompts de voz e stills de avatar/locação. Baseado no pipeline Sienna/Amos/Vivienne. Use SEMPRE que o usuário pedir um prompt de vídeo para um personagem/influenciador ("me dê um prompt de vídeo", "prompt para o reel", "text-over", "b-roll", "clipe de entrevista", "continue o vídeo"), mencionar um fluxo com ficha do personagem + locação + referência de voz, RELIGHT, estilo UGC, ou pedir para roteirizar/criar prompts de conteúdo para uma persona fictícia de redes sociais, mesmo sem citar uma ferramenta específica.
---

# Prompts de vídeo de influenciador UGC

Método da casa para criar prompts de vídeo de personagem que parecem conteúdo REAL de redes sociais: um influenciador fictício filmado com o celular, nunca uma peça publicitária. Refinado em três personagens (Sienna, 22 anos, relacionamentos; Amos, 101, saúde; Vivienne, 82, riqueza) e cerca de 40 prompts de produção.

## Formato da resposta

**Escreva seus comentários no idioma do pedido do usuário; os prompts que você entrega são SEMPRE em inglês.** Responda com: uma introdução curta no idioma do usuário (quais escolhas criativas você fez e por quê), depois UM prompt completo em inglês por vídeo, em um único bloco de código, e depois até 3 opções curtas de continuação no idioma do usuário. Entregue os prompts no chat; monte um .docx mestre só quando pedido ("monte em um documento"). Em lotes, um bloco de código por vídeo, com uma linha de cabeçalho curta no idioma do usuário.

## Passo 1 — Direcione para o formato certo

| Situação | Formato |
|---|---|
| O personagem fala para a câmera, filmando a si mesmo | **A. Clipe falado** (voz travada) |
| O personagem responde a um entrevistador fora de quadro | **B. Clipe de entrevista** |
| Sem diálogo; o roteiro entra POR CIMA, como overlay adicionado na pós | **C. B-roll mudo com texto por cima** |
| Parte 2 ou seguinte de um roteiro longo; a Parte 1 anexada como referência | **D. Continuação** |

Durações: o gerador tem teto de **30 segundos**. Estime a fala em ~165 palavras por minuto no ritmo normal e ~200+ no ritmo acelerado. O roteiro + o beat final precisam caber; perto do teto, reduza o beat pós-áudio para 1 a 2 s e anote "audio paced to ≤28s". Roteiros mais longos: divida em dois setups unidos por UM corte seco (com voz e som ambiente explicitamente contínuos através dele) ou escreva a Parte 2 como um prompt de Continuação. Nunca mais de um corte por geração.

## Passo 2 — Monte o prompt com estas seções, nesta ordem

As seções abaixo são os cabeçalhos do prompt final em inglês e ficam em inglês:

```
TOP PRIORITY (read first): numbered list of the 4-6 rules this specific video lives or dies by
=== REFERENCE KEY (attach in this order) ===  @image1 character / @image2 location / @audio1 voice (or @video1 for continuation)
CRITICAL — RELIGHT
IMAGE QUALITY
Style
Camera movement (or CAMERA & EDIT STRUCTURE when there is a cut)
ACTING TASK (talking/interview) or Performance (b-roll)
Physics
Composition
Consistency
Editing
Technical
ON-SCREEN TEXT: none. (Added in post by the team.)
Audio
Mood & tempo
SHOT BREAKDOWN (timed beats)
```

Cada seção merece seu lugar porque previne uma falha conhecida. Detalhes abaixo.

### REFERENCE KEY
- `@image1` = ficha do personagem. Descreva as âncoras de identidade LITERALMENTE e de forma idêntica em todo prompt daquele personagem (formato do rosto, cabelo, olhos, joias). A roupa é descrita por vídeo. Sempre acrescente: "identity reference ONLY (face, hair, outfit), NEVER its lighting".
- `@image2` = still da locação. "Scene reference only, generic, no brands, no readable text." Reutilize o mesmo still em todos os vídeos ambientados no mesmo lugar: é isso que mantém o mundo do personagem consistente.
- `@audio1` = narração pré-gerada: "this audio file is the ONLY spoken content; use it exactly as recorded" + uma linha descrevendo o registro da entrega, para que o rosto consiga acompanhá-la.

### CRITICAL — RELIGHT (obrigatório; as fichas de personagem são imagens planas de estúdio branco)
Descarte por completo a iluminação da referência; reilumine o sujeito do zero para a cena: nomeie a luz principal e sua direção, o preenchimento, pelo menos UM REBOTE DE COR vindo de uma superfície nomeada, e sombras de contato verdadeiras que o ancorem. Feche com: "must look physically present and photographed in the location — never a cut-out pasted from a white background; never brighter than the environment." Pular isso produz o visual de adesivo colado.
Se a luz NÃO puder mudar durante a tomada (por exemplo, amanhecer), acrescente uma linha LIGHT STABILITY: "the lighting state is constant — not a time-lapse." Os modelos adoram comprimir nascer do sol em 10 segundos.

### IMAGE QUALITY — escolha UM visual por personagem e mantenha
- **Flagship moderno e limpo** (personagens luxuosos/jovens): limpo, brilhante, nítido; sem ruído, névoa ou vinheta; pele real, sem suavização, sem color grading cinematográfico, sem granulado de filme.
- **Celular antigo ~2016, retrô** (personagens rústicos/nostálgicos): suavidade de 720p–1080p, faixa dinâmica estreita com janelas/céu estourados, balanço de branco amarelo-quente, leve ruído nas sombras, leve compressão, autoexposição lenta, mas NUNCA granulado de filme, vinheta nem FILTROS de envelhecimento; a degradação é honesta, não estilizada.
Os dois visuais compartilham: realismo de pele no nível dos poros, "no waxiness, no plastic, no AI-smooth face".

### Câmera — VIVA, nunca produzida
A linguagem de "tripé fixo" mata a autenticidade. Escolha um setup vivo e escreva suas imperfeições:
- **Apoiada**: encostada em livros / um vaso / um bule / um pote; abre com uma leve oscilação de acomodação ao achar o apoio e depois trava com uma inclinação casual discreta, sutil respiração do sensor e uma respiração de foco automático.
- **Selfie na mão**: o próprio braço estendido, balanço de caminhada, leve distorção grande-angular da câmera frontal; a variedade de ângulos vem do PERSONAGEM subindo/descendo o celular, nunca de cortes.
- **Abertura com posicionamento**: a gravação já está rodando enquanto a pessoa apoia o celular, com rosto próximo e distorcido, o mundo balançando, oscilação de acomodação e o quadro travando. Opcionalmente nunca é recolhido (termina no meio do momento, ainda gravando).
- **Na mão de acompanhante/assistente**: microbalanço de quem está em pé, um pequeno reenquadramento humano, um ajuste de passo.
- **Montada em veículo**: enquadramento travado, mas com a vibração e o balanço reais do trajeto; luz em movimento passando pelo rosto.
Sem giros nem viradas de costas para a câmera, a menos que pedido. Toda mudança de ângulo é motivada pelas próprias mãos ou pelo corpo do personagem.

### ACTING TASK (a seção de atuação para tudo que tem rosto)
Nunca dirija resultados ("levante a sobrancelha", "fique triste") como o núcleo. Dirija uma tarefa em que o ator esteja envolvido:
```
ACTING TASK — [NAME] (fully invested; the work reads through the eyes / stillness / brow line):
SCENE DIRECTION (unspoken): one line — what this take is FOR.
MOTIVE (fuel): why THIS person pushes it — rooted in their backstory.
GOAL: their personal fight in this take.
OBSTACLE: what presses against the line; what one crack costs.
TACTIC: what they DO to the viewer/partner, with eye-work as action (checking the lens after each point: did it land?).
Moment to moment: one beat per dialogue phrase — "«words»" — action verb + what the eyes check. Mark where the register breaks (the break IS the delivery).
(Safety: gaze always engaged in the task — never frozen or glassy; natural blink cadence.)
```
Ações físicas (contar nos dedos, manusear um objeto, ajustar um anel no meio da frase) são bem-vindas como o CANAL da tarefa, amarradas às palavras exatas. Adjetivos de emoção como instrução estão banidos; o público recebe o sentimento porque ninguém o interpreta.

### Objetos e outras pessoas
- Todo objeto que se move precisa EXISTIR DESDE O PRIMEIRO FRAME (óculos na cabeça, celular nas mãos, moeda nos dedos) com uma PROP RULE: "does not appear, disappear or change design; moves only in the scripted beat(s)." Do contrário, ele se materializa do nada.
- Os gestos-assinatura do personagem são RACIONADOS: um gesto-assinatura (o olhar por cima dos óculos da Vivienne, o aceno lento de fechamento do Amos) usado só em beats-chave, para continuar sendo uma marca registrada.
- Outras pessoas: nas bordas do quadro, desfocadas, rostos NUNCA visíveis: protege a consistência e o foco.
- Telas de celular/TV no quadro: sempre ilegíveis/genéricas (sem artefatos de texto de IA legíveis).

### Sem propriedade intelectual (regra rígida)
Sem marcas reais, logotipos, emblemas, adesivagens, matrículas de aeronave, placas, letreiros legíveis, nomes de lugares nem música protegida por direitos autorais. Carros são "generic [style] design, no badges"; bolsas "no brand charms". Nomes de marcas falados em um roteiro fornecido são decisão editorial do cliente, mas os VISUAIS continuam genéricos. Figurino modesto, totalmente vestido, o tempo todo.

### Audio
Falado: sincronia labial exata com o @audio1, "lips completely still when the audio is silent, no added words, no other voices"; diálogo citado LITERALMENTE; entrevistadores ficam sem microfone no quadro, com timbre diferente, nunca em cena; a voz corre sem emendas através de qualquer corte. B-roll: "NO dialogue anywhere — ambient SFX only", de 3 a 5 sons diegéticos específicos, abafados sob todo o resto. Música: nenhuma. Texto na tela: nenhum, adicionado na pós.

### SHOT BREAKDOWN
Beats cronometrados (0.0–4.0s — …) amarrados às frases do diálogo ou a microações; um beat central nomeado (THE PAUSE / THE FLIP / THE SIGNATURE); um beat final pós-áudio; final amigável a loop para b-roll (última pose ≈ primeira).

## Formato D — Continuação (Parte 2 alimentada com a Parte 1 como referência)
Abra com: "CONTINUE THE VIDEO from the last frame of the attached reference clip — seamlessly, with no visual reset of any kind." Depois diga que TODOS os visuais (a mulher, o ambiente, a roupa, a luz, o enquadramento, a posição da câmera) vêm do último frame: NÃO descreva enquadramento, proximidade, iluminação nem locação; o clipe de referência É essa informação. Mantenha apenas: TOP PRIORITY, REFERENCE KEY (@video1 + @audio1), a linha de retomada ("picks up mid-gesture exactly where the last frame leaves them"), ACTING TASK, Physics mínima ("everything continues as in the reference"), Editing, Audio, SHOT BREAKDOWN.

## Particularidades do b-roll com texto por cima (formato C)
O roteiro vira um overlay que o cliente adiciona na pós, então: TEXT-SAFE FRAME (terço superior visualmente calmo, sujeito nos dois terços inferiores), uma microação com um pequeno arco (nem pose, nem caos), 8 a 12 s amigável a loop, mundos variados ao longo da série (roupa diferente em TODO vídeo; o penteado muda só de vez em quando, como um evento).

## Prompts de voz
Um bloco entre colchetes: `[voice: age+gender, accent with anti-drift qualifiers ("not posh"/"not frail"), timbre, pacing, signature quirks ("a drawled darling"), energy]` + uma linha-semente tirada dos roteiros reais do personagem, contendo as pausas-assinatura dele. Uma boa semente vira o @audio1 de tudo; só a nota sobre o espaço de gravação muda por formato (sala/na mão/microfone próximo).

## Stills de apoio (mesma lógica de relight)
Avatares: 1:1, o rosto preenche o quadro, a expressão-marca de cada personagem (sorriso aberto / olhos calorosos sem sorriso / sorriso de canto atrás dos óculos escuros). Locações: cenas vazias, sem pessoas, "lived-in not staged", com a luz já planejada para a luz principal do vídeo futuro. Fotos estilo iPhone: "authentic candid iPhone photo, casual imperfect framing, mild HDR, true-to-life colors, subtle sensor grain, no retouching, looks like a real photo from her camera roll."

## Tabela de falhas conhecidas → correção
| Sintoma | Correção |
|---|---|
| Personagem com cara de adesivo colado | Bloco RELIGHT ausente/fraco: nomeie direção da luz principal + rebote de cor + sombras de contato |
| Objetos aparecem do nada | O objeto existe desde o primeiro frame + PROP RULE |
| Time-lapse de nascer/pôr do sol | Linha LIGHT STABILITY |
| Polido demais, cara de anúncio | Câmera viva: oscilação de acomodação, inclinação casual, respiração de foco automático; nunca "tripod" |
| Olhos mortos e vidrados | ACTING TASK com trabalho dos olhos como ação + linha de segurança sobre piscar |
| O rosto deriva | "face and identity match @image1 100% for the entire take" + redação idêntica das âncoras |
| Atuação exagerada/de marionete | "never staged, never stiff, never puppet-like"; tarefa em vez de coreografia |
| Fala no idioma errado | "speaks ONLY English throughout, never Chinese or any other language" no TOP PRIORITY e no Audio |
| Não cabe em 30 s | Nota de ritmo acelerado, áudio acelerado em 1.05x, ou dividir com um corte seco / continuação |
