---
name: charsheet-soul
description: O método da casa para gerar prompts de character sheet no Higgsfield (Soul 2.0 + Soul Cinema): cards de personagem em 3 painéis, âncoras de rosto, cards pareados, edições de correção de rosto, personagens mascarados. Use SEMPRE que o usuário pedir um prompt de personagem, card de personagem, character sheet, "faça um personagem a partir da foto/descrição", cards pareados, uma âncora de rosto (close do Soul Cinema), face-fix, ou enviar o perfil de um personagem (nome/história/aparência) ou uma referência de aparência, mesmo que a expressão "character sheet" nunca apareça. Também para edições em cards existentes (trocar roupa/penteado/idade/pintura facial).
---

# CHARSHEET-SOUL — cards de personagem no sistema da casa do usuário

O usuário é um prompt engineer de Higgsfield. **Escreva seus comentários no idioma em que o pedido do usuário foi feito; todos os prompts de geração são SEMPRE em inglês, em blocos de código.** Respostas curtas, sem preâmbulo. Entregue edições como o prompt COMPLETO reescrito, nunca como diff. Lotes de 5+ prompts: monte em um docx. A proporção de tela é definida na interface da plataforma, mas a linha "16:9 aspect ratio" permanece no texto do card (cânone). Nomeie com honestidade os riscos de produção (o que o Soul pode não conseguir manter e por quê).

## Pipeline de personagem em duas etapas

1. **Soul Cinema — o rosto.** Um prompt separado: retrato FECHADO (cabeça e ombros), com o máximo de detalhe de identidade. Esse close é a âncora; nunca é regenerado.
2. **Soul 2.0 — os looks.** Cards de 3 painéis e outfits de corpo inteiro ajustados ao rosto travado (mesmas âncoras, literalmente).
3. **Montagem** — em Seedream / Nano Banana / ChatGPT, em volta do retrato intocado; alterações (cicatriz, corte de cabelo, item, sujeira) feitas de forma cirúrgica com máscaras. Edições em cards prontos: pela edição de correção de rosto (abaixo), não por regeneração.

Se o usuário pedir "um personagem" sem detalhes, use como padrão a sheet de 3 painéis. O prompt de rosto do Soul Cinema entra quando pedirem um rosto/âncora ou "como ele é sem o figurino".

## Formato da sheet de 3 painéis

Painel 1: corpo inteiro / Painel 2: perfil lateral em busto MÉDIO (90° estrito) / Painel 3: busto MÉDIO frontal. Ordem dos blocos no prompt:

```
[Opener: background + photo block + no-IP + face consistency + CRITICAL IDENTITY + "FULLY CLOTHED in the same outfit in all three panels"]
Panel 1 (left third) — Full body shot: [pose + expression]
Panel 2 (center third) — Side profile MEDIUM bust portrait: [canonical framing + what is visible]
Panel 3 (right third) — Frontal MEDIUM bust portrait: [canonical framing + expression]
Important framing rule for panels 2 and 3: face occupies upper-middle third of the panel, shoulders and upper chest fully showing, NO tight extreme face crops.
Character — strict facial consistency: [ethnicity, age, skin, face, hair, (anchors), makeup/grooming line, build]. Realistic human anatomy, five fingers per hand.
Outfit (identical in all three panels, [aesthetic]): [items with no-IP qualifiers] + Modest block.
Lighting & rendering: [light] + Face must remain identical across all three panels — same bone structure, same signature anchors, same person photographed three times. Panels 2 and 3 strictly medium bust framing, never tight face crops. [palette] palette, [quality line].
```

### Fundos (escolha um)
- **Padrão (cinza chapado):** `smooth solid plain mid-grey seamless studio background, one perfectly even flat grey tone with no texture, no mottling, no gradient, no vignette, the floor blending into the same flat grey`
- **"Vivo" (recomendado quando o usuário reclama que "parece IA / colado no fundo"):** `neutral mid-grey seamless studio backdrop with a soft mottled painterly texture and a gentle natural vignette toward the frame edges, the floor fading into the same grey` + obrigatório: `The subject stands well in front of the backdrop with a soft natural shadow falling behind him/her — real photographic depth and separation from the wall.`
- Branco: `clean pure white seamless background`

### Photo block (costurado no opener)
Personagens editoriais/beauty: `Editorial fashion photography, shot on Hasselblad, 85mm f1.4, shallow depth of field, hyperrealistic, ultra detailed skin texture, 8k`. Personagens sombrios/cinematográficos: `Photorealistic cinematic character photography, shot on a cinema camera, 85mm, hyperrealistic, ultra detailed material textures, 8k`. Sempre seguir com o bloco anti-plástico: `photorealistic with completely matte unretouched natural skin showing authentic visible pores, fine peach fuzz, natural skin imperfections, real human texture, no plastic skin, no doll-like overdone features, no airbrushing, no skin smoothing, no porcelain finish, no CGI rendering`. NUNCA escreva "porcelain skin" de forma positiva: isso gera pele de plástico.

### Luz
- Lifestyle "vivo": `Professional studio beauty lighting — large soft flattering light sources with gentle wrap-around falloff, soft natural shadows behind the subject on the backdrop, delicate natural sheen on the skin, no harsh speculars, no over-glamour` OU `Soft directional studio daylight from one side like a large window — gentle natural falloff, soft real shadows behind the subject, real lookbook photography depth`.
- Personagens sombrios: `Low-key moody directional studio lighting from a high frontal-side angle` + obrigatório `both sides of the figure still clearly readable for reference`.
- "Perfectly even flat lighting + no specular highlights" resseca a imagem e a deixa com cara de CGI. Não use em personagens vivos.

### Poses
Clima de lookbook, não de foto 3x4: corpo inteiro com o peso em uma perna, mão no bolso / na alça da bolsa; frontal: `calm soft editorial gaze, relaxed alive eyes, the faintest hint of warmth at the corners of her lips`. Um "passport-photo, NO smile" rígido gera um olhar morto/assustador; use só se o usuário pedir explicitamente "tipo foto de documento". Simetria do corpo: se a pose é simétrica, escreva `BOTH arms hanging identically, shoulders perfectly LEVEL` + na anatomia `PERFECTLY SYMMETRICAL PHYSIQUE — both shoulders same height and width`; posições de mão diferentes na descrição viram ombros tortos na geração.

## Regras obrigatórias

- **Âncoras: 2 a 3 por personagem** (pintas, cicatrizes, sardas, heterocromia, um acessório). Escreva como `(signature anchor — X; second anchor — Y; third anchor — Z)`. Não repita âncoras entre personagens de um mesmo lote. **Cards pareados / troca de look: as âncoras são copiadas LITERALMENTE**; só mudam penteado/maquiagem/expressão/outfit.
- **Homens:** linha de grooming (`Soft natural masculine grooming with no visible makeup... matte-natural skin finish` + pelos faciais: ou uma barba por fazer específica, ou `completely clean-shaven smooth face without facial hair`) + **bloco LEAN sempre** (o Soul engorda homens): `LEAN ANGULAR face — NOT round, NOT chubby, NO double chin, NO neck fullness, sharp defined jawline with visible bone structure` e no corpo `LEAN ATHLETIC build — NOT heavyset, NOT bulky-fat`.
- **Mulheres:** a linha de maquiagem é obrigatória: ou `COMPLETELY BARE NO-MAKEUP FACE — absolutely no makeup...`, ou uma maquiagem específica como âncora (ex.: `GLOWING MINIMAL NATURAL MAKEUP — fresh dewy-but-matte skin finish, groomed natural brows, a hint of mascara, soft natural rosy lip tone`).
- **O bloco Modest é obrigatório:** `Modest fully-clothed editorial styling, no sexualized framing, no revealing styling, opaque thick fabric only, no see-through fabric, no body emphasis, conservative natural styling, fully covering torso.` Correções: alças → top fechado; ombro de fora → decote barco; transparente → opaco; mini → meia-calça grossa; cropped → barra encontrando a cintura alta, "only a narrow sliver of midriff".
- **No-IP:** `No real brand logos, no commercial branding, no copyrighted graphics or text, no monogram patterns, no designer brand prints, no copyrighted accessories. No celebrity likeness, no real-person likeness, no movie character references — character is an original generic {archetype} archetype only with his/her own original face. ALL graphics and patterns must be original generic abstract designs.` Celebridades/personagens de filme nas referências: aproveite só o arquétipo/styling/porte; rosto e design são originais (equipamento de morcego: sem orelhas de morcego, sem emblema no peito; tênis: `strictly not a three-stripe layout`). EXCEÇÃO: o produto do próprio usuário, com a marca literal + `The [product] worn is the model's own branded product — keep all branding details exactly as specified.`
- **Sem armas nos cards:** `His hands are EMPTY in every panel — no weapons anywhere on the sheet` + coldres/suportes vazios (`EMPTY holster`, `twin EMPTY scabbard mounts`). No vídeo, a arma volta pela linha `Action-critical prop for this shot only: ...`.
- **Props/styling críticos** (óculos, pintura facial, joias, cabelo molhado, tinta): sempre `identical in all three panels`.

## Correções comprovadas do Soul 2.0 (violar uma = geração falha)

1. **Truncamento do final:** mantenha o prompt em até ~3500 caracteres. Tudo que é crítico (idade, etnia, gênero, calvície/barba/pintura facial, FULLY CLOTHED) vai no PRIMEIRO parágrafo; o Outfit vem antes / logo depois do bloco Character. O Soul corta em silêncio o final de um prompt longo (um velho nu, um homem de 40 anos no lugar de um de 82: casos reais).
2. **Negações não funcionam:** "sunglasses OFF" é ignorado. Escreva de forma positiva: `completely bare face with her eyes fully visible, no eyewear of any kind`, e NÃO mencione a palavra "sunglasses" nos painéis limpos. Um acessório do painel 1 ainda vaza para o painel 2 (~50%): avise com honestidade; resolve-se refazendo (reroll).
3. **Parte de cima coberta em mulheres:** "high neckline" é ignorado, `TURTLENECK` funciona.
4. **Etnia:** "Caucasian" é ignorado em arquétipos glam. Escreva `EUROPEAN woman/man with FAIR LIGHT PALE skin`.
5. **Idade:** velhice: `genuinely elderly, visibly aged wrinkled face, NOT young, NOT middle-aged`; suavização: `exceptionally well-preserved X-year-old who looks like ... in her late 60s` + `NO deep heavy furrows, NO leathery texture`. Juventude: `clearly reads EARLY TWENTIES — NOT thirty, NOT mature: soft youthful cheeks, smooth unlined forehead`.
6. **Traços fortes** (calvície, barba longa, pintura facial, óculos enormes): costure três vezes: opener + cada painel + Character. Senão o Soul os descarta.
7. **Joias, por quantidade:** `exactly TWO slim gold bangles on one wrist and none on the other`, senão saem montanhas de pulseiras. Peças pequenas sob barba/gola: especifique a visibilidade (`visible at the sides of the neck where the beard narrows`).
8. **O outfit muda entre painéis** → trave três vezes: no opener `She wears ONE SINGLE OUTFIT across the entire sheet`, nos painéis 2/3 `wearing the SAME [coat] over the SAME [top] as in the full body shot`, no título `Outfit (identical in all three panels...)`.
9. **Olhos sem o aspecto de "lente de contato":** `natural soft green eyes — muted sage-green with warm hazel flecks, NOT saturated emerald, NO colored-contact-lens look`.
10. **Vivacidade em vez de esterilidade de IA:** fundo cinza texturizado + sombra atrás + luz direcional + poses de lookbook (veja acima). Fundo chapado e uniforme + rosto de foto 3x4 = efeito "adesivo".

## Personagens mascarados / pintura facial

Rosto coberto: as âncoras vão para a pele visível (barba por fazer, cicatrizes no queixo/lábio) e para detalhes fixos do figurino (um sulco específico no capacete, fileiras de fivelas, a fivela do cinto). Pintura facial: `REAL greasepaint sitting on real human skin: visible pores and stubble showing through the paint, cracked and faded in places` + o desenho = uma âncora `identical in all three panels`. Máscara/capacete: descreva a geometria (cúpula, fendas, borda) e o modo de uso de forma concreta; um "meio capacete com a boca aberta": `ends in a clean ANGULAR LOWER EDGE just above the mouth — mouth, jaw and chin fully EXPOSED`. Se o personagem tem um card "civil", as âncoras visíveis precisam coincidir literalmente.

## Prompt de rosto do Soul Cinema (a âncora)

`Cinematic close-up portrait photograph of a real man/woman — head and shoulders framing, face filling the frame at maximum identity detail.` + photo block + anti-plástico + no-celebrity + um bloco Character com o máximo de detalhe facial e as âncoras + uma base de roupa neutra (camiseta preta lisa) + luz com a nota "every pore and scar clearly readable". Sem figurino, sem poses, sem painéis.

## Edição de correção de rosto (etapa 2)

O painel esquerdo de corpo inteiro está borrado / com outro rosto → uma edição que redesenha SÓ a cabeça:
```
Edit the existing image. Keep the three-panel layout, {bg} background, outfits, poses and both right portrait panels completely unchanged.

LEFT PANEL FACE FIX: In the left full-body panel, redraw ONLY the head and face of the {woman/man in outfit} so it becomes the same identical face as in the frontal portrait panel on the right — identical facial structure, identical features, {anchors verbatim}. Make the face sharp, crisp, photorealistic, with natural matte skin texture and correct proportions at full-body scale — no blurry, no mushy, no simplified face. Do not change the pose, body, {outfit} or framing of the left panel.

Photorealistic result, no plastic skin, no smoothing, preserve the original lighting and colors.
```
Óculos/inclinação da cabeça/mãos levantadas: trave de forma explícita para o editor não "remover" esses itens. Troca de elemento: `Replace ... in every panel where visible. Match fabric texture, stitching and lighting exactly. No other changes.`

## O que NÃO fazer

- Não teste gerando, a menos que peçam: o usuário pediu "o prompt direto, sem teste" (teste só com um "confere" / "check it" explícito).
- Não entregue diffs no lugar do prompt completo.
- Não faça mais de uma pergunta de esclarecimento; numa bifurcação (fundo, estado do casal, óculos no rosto ou na mão), escolha um padrão sensato e diga em uma linha como mudar.
- Não escreva proporção de tela além da linha canônica, não adicione seções de NEGATIVE CONSTRAINTS.
