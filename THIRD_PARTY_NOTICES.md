# Créditos e licenças de terceiros

Este repositório redistribui agentes, skills, comandos e regras de outros projetos. Cada pack em `packs/` mantém a licença da sua fonte. Os textos completos das licenças estão em [`licencas/`](licencas/); arquivos `LICENSE`, `LICENSE.txt`, `NOTICE.md` e licenças de fontes que estão dentro das pastas das skills foram preservados como vieram.

## Por fonte

| Packs | Fonte | Licença | Titular | Alterações feitas aqui |
|---|---|---|---|---|
| `agency-*` (18 packs) | [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents) | MIT | AgentLand Contributors | Organização em packs; 17 descrições reescritas em português (14/12/2026); agente novo `transformation-portfolio-manager`. |
| `ecc-*` (23 packs) | [affaan-m/everything-claude-code](https://github.com/affaan-m/everything-claude-code) | MIT | Affaan Mustafa | Organização em packs; arquivos de suporte do ECC (hooks, scripts, configs) não incluídos. |
| `ecc-operacoes` (skills) | everything-claude-code | Apache 2.0 | ver `LICENSE` de cada skill | Nenhuma no conteúdo. |
| `ecc-core/skills/context-and-decisions` | everything-claude-code | MIT | Matt Pocock | Nenhuma no conteúdo. |
| `ecc-pesquisa/skills/osint-investigation` | everything-claude-code | CC BY-SA 4.0 | ver a pasta da skill | Nenhuma no conteúdo. Derivados desta skill devem manter a CC BY-SA 4.0. |
| `claude-skills-*` (9 packs) | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | MIT | Alireza Rezvani | Descrições reescritas em português (16/12/2026). |
| `anthropic` | [anthropics/skills](https://github.com/anthropics/skills) | Apache 2.0 | Anthropic, PBC | Nenhuma no conteúdo. Avisos de componentes de terceiros em `licencas/anthropic-skills-THIRD_PARTY_NOTICES.md`; fontes com licença OFL em `canvas-design/canvas-fonts/`. |
| `hyperframes` | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache 2.0 | HeyGen | Nenhuma no conteúdo. Os efeitos sonoros em `media-use/audio/assets/sfx/` seguem a Pixabay Content License, como no projeto original. |
| `open-design` | Open Design | Apache 2.0, com licenças MIT/Apache próprias em várias skills | ver `licencas/open-design-Apache-2.0.txt` e a pasta de cada skill | Nenhuma no conteúdo; 15 skills repetidas de outras fontes não foram incluídas. |
| `openmotion` | OpenMotion | Apache 2.0 | ver `licencas/openmotion-LICENSE.txt` e os `NOTICE.md` internos | Removidos os vídeos de referência de `openmotion-presenter-story` (material de criadores, fora da licença); `vendor/gsap-*` segue a licença própria da GSAP. |
| `agent-reach` | [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | MIT | Panniantong | Nenhuma no conteúdo. |
| `conteudo` | Packs Claude Head of Content e Claude Social Media Manager | Material de terceiros com redistribuição permitida | autores originais dos packs | Traduzido para o português do Brasil e adaptado como skills com índice (12/2026). |
| `influenciador-ia` | Plugins de influenciador de IA para o Claude | Material de terceiros com redistribuição permitida | autores originais dos packs | Traduzido para o português do Brasil; `content-engine` renomeada. |
| `sistema`, `produtos-digitais` | este repositório | MIT ([LICENSE](LICENSE)) | fguazelli | `produto-digital` é adaptada de `digital-product` (pack `influenciador-ia`). |

## O que não foi incluído

- **Skills do Figma** do plugin do opencode: são material da Figma, regido pelos termos de desenvolvedor da Figma, e não pela licença MIT do opencode. Use o plugin oficial do Figma.
- **Vídeos de referência** de `openmotion-presenter-story`: trechos de vídeos de criadores de conteúdo.

## Marcas

Nomes e logotipos como Claude, Anthropic, Figma, HeyGen, LinkedIn, Instagram e TikTok pertencem aos seus titulares e aparecem aqui só para identificar os produtos. Este repositório não tem vínculo com nenhum deles.

## Encontrou algum problema?

Se você é autor de algum material deste repositório e algo aqui não respeita a sua licença ou a sua vontade, entre em contato pelo perfil do GitHub (`fguazelli`) que o material é corrigido ou removido.
