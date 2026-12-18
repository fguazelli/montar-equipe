# Pacote de agentes revisados — 14/12/2026

Este pacote tem 18 arquivos:

- **17 agentes do acervo com a descrição reescrita.** Só a linha `description:` mudou; o resto do arquivo está igual ao original.
- **1 agente novo:** `transformation-portfolio-manager.md` (Gestor de Portfólio de Transformação).

## Como instalar

1. Faça uma cópia de segurança da pasta `%USERPROFILE%\.claude\agents` (ou `~/.claude/agents`).
2. Copie os 18 arquivos `.md` deste pacote para essa pasta, substituindo os de mesmo nome.
3. Reinicie o Claude Code (ou abra uma nova sessão) para ele recarregar os agentes.

## O que mudou nas descrições

Todas seguem o mesmo formato, porque a descrição é o que o Claude lê para escolher o agente:

1. **Use para…** a situação concreta, em português
2. **Entrega…** o que sai do agente
3. **Não use para… (use X)** o limite e o agente certo para aquele caso

| Agente | Nota B antes | Nota B depois |
|---|---|---|
| Change Management Consultant | 6,5 | 10,0 |
| Organizational Psychologist | 6,6 | 9,6 |
| Corporate Training Designer | 6,5 | 10,0 |
| HR Onboarding | 7,4 | 9,6 |
| Operations Manager | 9,1 | 10,0 |
| Product Manager | 6,8 | 9,6 |
| Business Strategist | 6,5 | 9,1 |
| PR & Communications Manager | 6,8 | 9,6 |
| Research Synthesist | 6,1 | 10,0 |
| Executive Summary Generator | 6,8 | 9,2 |
| Chief of Staff | 6,5 | 9,6 |
| Workflow Architect | 6,8 | 9,6 |
| Multi-Agent Systems Architect | 8,1 | 10,0 |
| Agents Orchestrator | 6,1 | 9,1 |
| Analytics Reporter | 5,9 | 9,2 |
| Data Privacy Officer | 4,7 | 7,1 |
| Meeting Notes Specialist | 6,8 | 9,3 |
| **Média** | **6,7** | **9,4** |

Avisos que entraram nas descrições porque o texto do agente pede:

- **HR Onboarding:** legislação e benefícios seguem a realidade dos EUA; adaptar à CLT.
- **Data Privacy Officer:** a base é GDPR e CCPA, com só uma menção à LGPD; validar com o jurídico.
- **Business Strategist:** exige dados de mercado; sem eles, cada número deve vir marcado como premissa.
- **Agents Orchestrator:** serve só para pipeline de desenvolvimento de software, não como orquestrador geral.

## Agente novo: Gestor de Portfólio de Transformação

Cobre a lacuna de gestão de projetos do acervo (a categoria tinha mediana 4,7):

- triagem de demandas, priorização com critérios ponderados e capacidade
- status consolidado com regra explícita de RAG
- riscos e dependências entre projetos
- pauta e registro de comitê, e plano de transição entre áreas

Regras centrais: não inventa status, número, data ou dono; marca premissas; mostra a conta da priorização; toda entrada vem com o que sai. Ferramentas: só leitura e escrita de arquivos, sem acesso a terminal.

Nota pela mesma régua do acervo: **A = 8,0** (13º de 284) e **B = 10**.

## Limites desta medição

- **A régua foi ajustada antes desta rodada**, e o ajuste vale igual para os 283 agentes. Agora ela conta o "não use para" da descrição (antes só olhava o corpo do texto) e reconhece termos em português.
- **Parte da alta é efeito da própria régua.** As descrições foram escritas conhecendo os critérios, e descrições em português ficam naturalmente distantes das outras, que estão em inglês, o que infla a Distinção.
- **O teste que vale é o uso real.** Faça 10 pedidos típicos do seu dia a dia no Claude Code e veja se ele escolhe o agente certo. Ajuste a descrição de quem errar.
- **Os pesos e critérios da matriz de priorização do agente novo são sugestões** e devem ser acordados com o patrocinador antes do uso.
