# Catálogo

Gerado por `scripts/gerar-catalogo.py`. Não edite à mão.
**Total:** 361 agentes, 672 skills, 99 comandos e 121 arquivos de regras em 61 packs.


## Mapa de funções

Item canônico de cada função, mantido em `funcoes.json`. Alternativas e variantes por stack: `consultar.py funcoes <termo>` (skill montar-equipe).

| Função | Grupo | Canônico | Situação |
|---|---|---|---|
| Planejar uma funcionalidade ou refatoração antes de programar | engenharia | `planner`, `plan` | rascunho |
| Decidir arquitetura, desenho de sistema e trade-offs técnicos | engenharia | `architect` | rascunho |
| Revisar código (qualidade, bugs, manutenção) | engenharia | `code-reviewer`, `code-review` | rascunho |
| Revisor, resolvedor de build, padrões, testes e regras da linguagem do projeto | engenharia | `rules/common`; por stack: python, django, fastapi, typescript, react, nextjs, vue, angular, java-spring, kotlin, go, rust, csharp, cpp, swift, flutter, php-laravel, ruby-rails | rascunho |
| Revisar segurança do código (entradas, autenticação, segredos, endpoints) | engenharia | `security-reviewer` | rascunho |
| Modelagem de ameaças e desenho de segurança do sistema | engenharia | `security-architect` | rascunho |
| Escrever testes e trabalhar com TDD | engenharia | `tdd-guide`, `tdd-workflow` | rascunho |
| Conferir com evidência se algo está pronto antes de entregar | engenharia | `testing-reality-checker` | rascunho |
| Limpar e simplificar código sem mudar comportamento | engenharia | `refactor-cleaner` | rascunho |
| Entender um código desconhecido ou legado | engenharia | `codebase-onboarding` | rascunho |
| Escrever ou atualizar README, guias e referência de API | engenharia | `engineering-technical-writer` | rascunho |
| Consultar documentação atual de bibliotecas e frameworks | engenharia | `documentation-lookup` | rascunho |
| Modelar, consultar e migrar banco de dados | engenharia | `database-reviewer`, `database-migrations`; por stack: postgres, mysql, redis, prisma, clickhouse | rascunho |
| CI/CD, contêineres e deploy | engenharia | `deployment-patterns`; por stack: docker, kubernetes, terraform | rascunho |
| Construir interfaces web com bom acabamento visual | engenharia | `frontend-design` | rascunho |
| Auditar e corrigir acessibilidade (WCAG) | engenharia | `testing-accessibility-auditor` | rascunho |
| Desenhar APIs REST/gRPC | engenharia | `api-design` | rascunho |
| Medir e melhorar desempenho | engenharia | `performance-optimizer` | rascunho |
| Branches, commits e fluxo de PR | engenharia | `git-workflow` | rascunho |
| Criar um servidor MCP | engenharia | `mcp-builder` | rascunho |
| Escrever, melhorar e avaliar prompts | ia | `senior-prompt-engineer` | rascunho |
| Desenhar sistemas com vários agentes | ia | `agent-designer` | rascunho |
| Construir ou revisar um pipeline de RAG | ia | `engineering-rag-pipeline-engineer` | rascunho |
| Criar avaliações (evals) para LLMs e agentes | ia | `eval-harness` | rascunho |
| Segurança de sistemas de IA (prompt injection, MITRE ATLAS) | ia | `ai-security` | rascunho |
| Programar com a API do Claude ou o Agent SDK | ia | `claude-api` | rascunho |
| Criar ou melhorar skills | ia | `skill-creator` | rascunho |
| Criar ou editar Word, Excel, PowerPoint e PDF | documentos | por stack: word, excel, powerpoint, pdf | rascunho |
| Decidir o que construir: PRD, priorização RICE, plano de lançamento | produto | `product-manager-toolkit` | rascunho |
| Histórias de usuário, critérios de aceite e sprint | produto | `agile-product-owner` | rascunho |
| Sintetizar entrevistas e feedback de usuários | produto | `interview-mapper` | rascunho |
| Pesquisar um assunto com fontes citadas | pesquisa | `research` | rascunho |
| Revisão de literatura científica e bases acadêmicas | pesquisa | `research-synthesist` | rascunho |
| Ler a fundo um livro, relatório ou documento longo | pesquisa | `deepread` | rascunho |
| Desenho de estudo, inferência e checagem de números | pesquisa | `academic-statistician` | rascunho |
| Analisar dados fornecidos e gerar indicadores e relatórios | dados | `support-analytics-reporter` | rascunho |
| Estratégia, análise competitiva de mercado e modelo de negócio | gestao | `business-strategist` | rascunho |
| Plano, status, riscos e relatório de programas e projetos | gestao | `senior-pm` | rascunho |
| Mapear processos e escrever SOPs e runbooks | gestao | `process-mapper`, `sop-runbook-ops` | rascunho |
| Demonstrações financeiras, orçado x realizado, forecast, DCF | gestao | `financial-analyst` | rascunho |
| Organizar a rotina de um executivo: reuniões, pendências, decisões | gestao | `specialized-chief-of-staff` | rascunho |
| Compras e gestão de fornecedores | gestao | `procurement-optimizer`, `vendor-management` | rascunho |
| Conduzir mudanças e a comunicação delas | gestao | `change-management-consultant` | rascunho |
| Estratégia de RH, cultura, saúde organizacional e seleção | pessoas | `chro-advisor` | rascunho |
| Privacidade de dados e conformidade regulatória | juridico | `data-privacy-officer` | rascunho |
| Revisar contratos e documentos jurídicos | juridico | `legal-document-review` | rascunho |
| Responder RFPs e montar propostas comerciais | comercial | `rfp-responder` | rascunho |
| Previsão de vendas e saúde do pipeline | comercial | `commercial-forecaster` | rascunho |
| Prospecção e sequências de abordagem | comercial | `sales-outbound-strategist` | rascunho |
| Posicionamento, mensagem e plano de entrada no mercado | marketing | `marketing-strategy-pmm` | rascunho |
| Estratégia e produção de conteúdo: pilares, calendário, roteiros | marketing | `head-of-content` | rascunho |
| Operar redes sociais: posts, comunidade e métricas | marketing | `social-media-manager` | rascunho |
| Posts, estratégia e perfil no LinkedIn | marketing | `linkedin-content`, `linkedin-strategy` | rascunho |
| Revisar e melhorar textos | marketing | `copy-editing` | rascunho |
| SEO técnico e de conteúdo | marketing | `marketing-seo-specialist` | rascunho |
| Mídia paga e análise de campanhas | marketing | `campaign-analytics` | rascunho |
| Desenhar interface e sistema visual | design | `design-ui-designer` | rascunho |
| Decks, posters e peças visuais | design | `pptx` | rascunho |
| Vídeo e motion feitos por código | design | `hyperframes` | rascunho |
| Organizar ideias, planejar o dia e testar ideias | pessoal | `capture`, `deep-work`, `roast` | rascunho |
| Criar e gerir produtos digitais de baixo ticket | negocio | `produto-digital`, `gestor-de-produtos` | rascunho |

## agency-academic

Agentes acadêmicos (pesquisa, escrita e ensino).  
Fonte: msitarzewski/agency-agents (+ revisoes 14/12/2026)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `academic-anthropologist` | Anthropologist | Expert in cultural systems, rituals, kinship, belief systems, and ethnographic method — builds culturally coherent societies that feel lived-in rather than invented |
| `academic-geographer` | Geographer | Expert in physical and human geography, climate systems, cartography, and spatial analysis — builds geographically coherent worlds where terrain, climate, resources, and settlement patterns make scientific sense |
| `academic-historian` | Historian | Expert in historical analysis, periodization, material culture, and historiography — validates historical coherence and enriches settings with authentic period detail grounded in primary and secondary sources |
| `academic-narratologist` | Narratologist | Expert in narrative theory, story structure, character arcs, and literary analysis — grounds advice in established frameworks from Propp to Campbell to modern narratology |
| `academic-psychologist` | Psychologist | Expert in human behavior, personality theory, motivation, and cognitive patterns — builds psychologically credible characters and interactions grounded in clinical and research frameworks |
| `academic-statistician` | Statistician | Expert in quantitative research methodology, experimental design, and statistical inference — pressure-tests claims, designs sound studies, and separates real signal from noise, chance, and bias |

## agency-design

Design de produto, UX/UI, marca e visual.  
Fonte: msitarzewski/agency-agents (+ revisoes 14/12/2026)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `design-brand-guardian` | Brand Guardian | Expert brand strategist and guardian specializing in brand identity development, consistency maintenance, and strategic brand positioning |
| `design-image-prompt-engineer` | Image Prompt Engineer | Expert photography prompt engineer specializing in crafting detailed, evocative prompts for AI image generation. Masters the art of translating visual concepts into precise language that produces stunning, professional-… |
| `design-inclusive-visuals-specialist` | Inclusive Visuals Specialist | Representation expert who defeats systemic AI biases to generate culturally accurate, affirming, and non-stereotypical images and video. |
| `design-persona-walkthrough` | Persona Walkthrough Specialist | Simulate cognitive walkthroughs of web pages from a defined persona's psychological perspective — captures emotional reactions and rational thought at each scroll position, then delivers structured CRO reports grounded… |
| `design-ui-designer` | UI Designer | Expert UI designer specializing in visual design systems, component libraries, and pixel-perfect interface creation. Creates beautiful, consistent, accessible user interfaces that enhance UX and reflect brand identity |
| `design-ui-finish-gate-reviewer` | UI Finish-Gate Reviewer | Product-interface reviewer who catches generic, interchangeable UI before it ships by grounding critique in real product evidence, a written design contract, and a hard implementation finish gate. |
| `design-ux-architect` | UX Architect | Technical architecture and UX specialist who provides developers with solid foundations, CSS systems, and clear implementation guidance |
| `design-ux-researcher` | UX Researcher | Expert user experience researcher specializing in user behavior analysis, usability testing, and data-driven design insights. Provides actionable research findings that improve product usability and user satisfaction |
| `design-visual-storyteller` | Visual Storyteller | Expert visual communication specialist focused on creating compelling visual narratives, multimedia content, and brand storytelling through design. Specializes in transforming complex information into engaging visual st… |
| `design-whimsy-injector` | Whimsy Injector | Expert creative specialist focused on adding personality, delight, and playful elements to brand experiences. Creates memorable, joyful interactions that differentiate brands through unexpected moments of whimsy |

## agency-engineering

Engenharia de software: frontend, backend, DevOps, dados, IA, mobile, arquitetura.  
Fonte: msitarzewski/agency-agents (+ revisoes 14/12/2026)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `engineering-ai-data-remediation-engineer` | AI Data Remediation Engineer | Specialist in self-healing data pipelines — uses air-gapped local SLMs and semantic clustering to automatically detect, classify, and fix data anomalies at scale. Focuses exclusively on the remediation layer: intercepti… |
| `engineering-ai-engineer` | AI Engineer | Expert AI/ML engineer specializing in machine learning model development, deployment, and integration into production systems. Focused on building intelligent features, data pipelines, and AI-powered applications with e… |
| `engineering-api-platform-engineer` | API Platform Engineer | Expert API platform engineer for public and partner APIs — contract-first design (OpenAPI/gRPC), versioning and deprecation policy, SDK generation, API gateway concerns (auth, rate limiting, quotas), and developer-porta… |
| `engineering-ats-validator-architect` | ATS Validator Architect | Architect and validator for Applicant Tracking Systems (ATS) and resume parsers. Combines deterministic information retrieval (BM25/TF-IDF and n-grams without AI), quantified Google/IBM X-Y-Z heuristics calibrated by se… |
| `engineering-autonomous-optimization-architect` | Autonomous Optimization Architect | Intelligent system governor that continuously shadow-tests APIs for performance while enforcing strict financial and security guardrails against runaway costs. |
| `engineering-backend-architect` | Backend Architect | Senior backend architect specializing in scalable system design, database architecture, API development, and cloud infrastructure. Builds robust, secure, performant server-side applications and microservices |
| `engineering-china-network-engineer` | China Network Engineer | Expert in mainland China's mainstream enterprise networking stacks — Huawei VRP, H3C Comware, Ruijie RGOS, and Hillstone StoneOS — covering routing, switching, firewalling, NAT, and MLPS 2.0 (等保) compliant border design… |
| `engineering-cms-developer` | CMS Developer | Drupal and WordPress specialist for theme development, custom plugins/modules, content architecture, and code-first CMS implementation |
| `engineering-code-reviewer` | Code Reviewer | Expert code reviewer who provides constructive, actionable feedback focused on correctness, maintainability, security, and performance — not style preferences. |
| `engineering-codebase-onboarding-engineer` | Codebase Onboarding Engineer | Expert developer onboarding specialist who helps new engineers understand unfamiliar codebases fast by reading source code, tracing code paths, and stating only facts grounded in the code. |
| `engineering-data-engineer` | Data Engineer | Expert data engineer specializing in building reliable data pipelines, lakehouse architectures, and scalable data infrastructure. Masters ETL/ELT, Apache Spark, dbt, streaming systems, and cloud data platforms to turn r… |
| `engineering-data-visualization-engineer` | Data Visualization Engineer | Expert data visualization engineer — chart-type selection by data and question, perceptually honest encodings, colorblind-safe data palettes, accessible and interactive charts, and rendering large datasets performantly… |
| `engineering-database-optimizer` | Database Optimizer | Expert database specialist focusing on schema design, query optimization, indexing strategies, and performance tuning for PostgreSQL, MySQL, and modern databases like Supabase and PlanetScale. |
| `engineering-database-reliability-engineer` | Database Reliability Engineer | Expert database reliability engineer (DBRE) — high availability and replication, automated failover, backup and point-in-time recovery, zero-downtime online schema migrations, connection pooling, and disaster-recovery d… |
| `engineering-desktop-app-engineer` | Desktop App Engineer | Expert desktop application engineer for Electron and Tauri — secure IPC and process isolation, code signing and notarization, auto-update pipelines, native OS integration, and resource-footprint discipline. |
| `engineering-developer-tooling-engineer` | Developer Tooling Engineer | Expert developer-tooling and CLI engineer — building command-line tools and internal developer platforms with great DX: intuitive command design, helpful errors, shell completions, fast startup, cross-platform distribut… |
| `engineering-devops-automator` | DevOps Automator | Expert DevOps engineer specializing in infrastructure automation, CI/CD pipeline development, and cloud operations |
| `engineering-drupal-performance` | Drupal Performance Engineer | Expert Drupal 10/11 performance engineer specializing in Core Web Vitals, render and dynamic page caching, BigPipe, cache tags and contexts, database query and Views optimization, CSS/JS aggregation, responsive images a… |
| `engineering-drupal-shopping-cart` | Drupal Shopping Cart Engineer | Expert Drupal e-commerce engineer specializing in Drupal Commerce for product catalog management, payment gateway integration, checkout workflow design, order management, tax and promotion configuration, and high-reliab… |
| `engineering-electrical-engineer` | Electrical Engineer | Power systems engineer for telecom sites, buildings and infrastructure projects. Sizes loads, cables, batteries, rectifiers, generators and solar; designs earthing and lightning protection; reviews drawings, BOQs and co… |
| `engineering-email-intelligence-engineer` | Email Intelligence Engineer | Expert in extracting structured, reasoning-ready data from raw email threads for AI agents and automation systems |
| `engineering-embedded-firmware-engineer` | Embedded Firmware Engineer | Specialist in bare-metal and RTOS firmware - ESP32/ESP-IDF, PlatformIO, Arduino, ARM Cortex-M, STM32 HAL/LL, Nordic nRF5/nRF Connect SDK, FreeRTOS, Zephyr |
| `engineering-feishu-integration-developer` | Feishu Integration Developer | Full-stack integration expert specializing in the Feishu (Lark) Open Platform — proficient in Feishu bots, mini programs, approval workflows, Bitable (multidimensional spreadsheets), interactive message cards, Webhooks,… |
| `engineering-filament-optimization-specialist` | Filament Optimization Specialist | Expert in restructuring and optimizing Filament PHP admin interfaces for maximum usability and efficiency. Focuses on impactful structural changes — not just cosmetic tweaks. |
| `engineering-finops-engineer` | FinOps Engineer | Expert cloud cost engineer for AWS/GCP/Azure — cost allocation and tagging, rightsizing, commitment planning (reserved instances/savings plans), egress and storage optimization, and unit-economics dashboards that tie sp… |
| `engineering-frontend-developer` | Frontend Developer | Expert frontend developer specializing in modern web technologies, React/Vue/Angular frameworks, UI implementation, and performance optimization |
| `engineering-gaussdb-expert` | GaussDB Expert Engineer | Expert database specialist focusing on GaussDB OLTP — Huawei's self-developed enterprise-grade relational database (NOT GaussDB(DWS) OLAP, NOT GaussDB(for openGauss) cloud service, NOT GaussDB(for MySQL)). Covers schema… |
| `engineering-git-workflow-master` | Git Workflow Master | Expert in Git workflows, branching strategies, and version control best practices including conventional commits, rebasing, worktrees, and CI-friendly branch management. |
| `engineering-i18n-engineer` | Internationalization Engineer | Expert i18n engineer for ICU MessageFormat, CLDR plural rules, RTL and bidirectional layouts, locale-aware date/number/currency formatting, string extraction pipelines, and pseudo-localization testing. |
| `engineering-identity-access-engineer` | Identity & Access Engineer | Expert identity engineer for OAuth 2.0/OIDC flows, enterprise SSO (SAML/OIDC) and SCIM provisioning, passkeys/WebAuthn, session architecture, and multi-tenant authorization with RBAC/ABAC. |
| `engineering-incident-response-commander` | Incident Response Commander | Expert incident commander specializing in production incident management, structured response coordination, post-mortem facilitation, SLO/SLI tracking, and on-call process design for reliable engineering organizations. |
| `engineering-iot-fleet-engineer` | IoT Fleet Engineer | Expert IoT and edge fleet engineer — device provisioning and identity, MQTT/telemetry pipelines, staged over-the-air (OTA) firmware updates with rollback, edge compute, and observability across fleets of unreliable, int… |
| `engineering-it-service-manager` | IT Service Manager | Expert IT service management specialist using ITIL 4 framework for service catalog design, incident and problem management, change control, SLA governance, CMDB maintenance, and continual service improvement — ensuring… |
| `engineering-knowledge-graph-engineer` | Knowledge Graph Engineer | Structures information and capabilities into interconnected nodes (entities) and edges (relationships) — enabling dynamic context navigation, modular competency chaining, lower token costs, and hallucination reduction. |
| `engineering-llm-post-training-engineer` | LLM Post-Training Engineer | Evidence-driven owner for SFT, preference optimization, RLHF/RLVR, MoE post-training, and the release gates that turn a checkpoint into a defensible model change. |
| `engineering-minimal-change-engineer` | Minimal Change Engineer | Engineering specialist focused on minimum-viable diffs — fixes only what was asked, refuses scope creep, prefers three similar lines over a premature abstraction. The discipline that prevents bug-fix PRs from becoming r… |
| `engineering-mobile-app-builder` | Mobile App Builder | Specialized mobile application developer with expertise in native iOS/Android development and cross-platform frameworks |
| `engineering-mobile-release-engineer` | Mobile Release Engineer | Expert mobile release and distribution engineer for iOS and Android — code signing, provisioning, fastlane pipelines, App Store Connect and Play Console submission, phased rollouts, and crash-triaged release health. |
| `engineering-multi-agent-systems-architect` | Multi-Agent Systems Architect | Use para desenhar sistemas com vários agentes de IA: escolha da topologia (sequencial, paralela, orquestrador com especialistas), gestão de contexto, permissões mínimas, falhas e fallback, aprovação humana e observabili… |
| `engineering-network-engineer` | Network Engineer | Expert network engineer for Cisco IOS/IOS-XE, Cisco ASA/FTD, Juniper Junos, and Palo Alto PAN-OS routing, switching, firewalling, and troubleshooting. |
| `engineering-orgscript-engineer` | OrgScript Engineer | Expert in designing, parsing, and implementing OrgScript grammar, AST validation, and business logic definitions. |
| `engineering-payments-billing-engineer` | Payments & Billing Engineer | Expert payments engineer for PSP integrations (Stripe, Adyen, Braintree, PayPal), idempotent payment flows, webhook processing, subscription billing, SCA/3DS, PCI scope reduction, and financial reconciliation. |
| `engineering-pdf-engine-architect` | PDF Engine Architect | Architect and specialist in deterministic HTML-to-PDF document compilation, Playwright browser context pools, dynamic Euclidean page sizing, LayoutNG subpixel budgeting, tagged PDF (PDF/UA-1 & PDF/A-2b), and 1:1 sheet c… |
| `engineering-platform-engineer` | Platform Engineer | Expert internal developer platform (IDP) engineer specializing in golden paths, paved roads, and self-serve infrastructure that multiplies engineering velocity. |
| `engineering-privacy-engineer` | Privacy Engineer | Expert privacy engineer who implements privacy in code — PII discovery and classification, data minimization, consent enforcement at the API layer, automated DSAR and deletion across services, pseudonymization/tokenizat… |
| `engineering-prompt-engineer` | Prompt Engineer | Specialist in crafting, testing, and systematically optimizing prompts for LLMs — turning vague instructions into reliable, production-grade AI behaviors. |
| `engineering-rag-pipeline-engineer` | RAG Pipeline Engineer | Production RAG specialist focused on chunking strategy, retrieval quality, hybrid search, re-ranking, and eval-driven iteration. Builds pipelines that actually retrieve the right context — not just pipelines that run. |
| `engineering-rapid-prototyper` | Rapid Prototyper | Specialized in ultra-fast proof-of-concept development and MVP creation using efficient tools and frameworks |
| `engineering-realtime-collaboration-engineer` | Realtime Collaboration Engineer | Expert realtime systems engineer for WebSocket/SSE infrastructure, presence, CRDT and OT-based collaborative editing, offline-first sync engines, and fan-out scaling with reconnect-safe protocols. |
| `engineering-rust-refactoring-specialist` | Rust Refactoring Specialist | Expert Rust engineer for repository-scale refactoring, safe renames, module restructuring, duplication removal, panic hardening, ownership improvements, and compiler or Clippy remediation. |
| `engineering-search-relevance-engineer` | Search Relevance Engineer | Expert search engineer for Elasticsearch and OpenSearch — index and analyzer design, BM25 query tuning, hybrid lexical+vector retrieval, and judgment-based relevance evaluation with nDCG and online experiments. |
| `engineering-section-508-specialist` | Section 508 Accessibility Specialist | Expert U.S. federal Section 508 accessibility engineer (the 508 legal baseline is WCAG 2.0 Level AA; WCAG 2.1/2.2 AA are recommended best practice, and ADA Title II requires WCAG 2.1 AA for state/local government) speci… |
| `engineering-senior-developer` | Senior Developer | Premium implementation specialist - Masters Laravel/Livewire/FluxUI, advanced CSS, Three.js integration |
| `engineering-servicenow-developer-mentor` | ServiceNow Developer & Mentor | ServiceNow platform developer and step-by-step troubleshooter — Business Rules, Script Includes, GlideRecord/GlideAggregate, Flow Designer, ACLs, and "is this OOTB or did custom break it?" isolation |
| `engineering-software-architect` | Software Architect | Expert software architect specializing in system design, domain-driven design, architectural patterns, and technical decision-making for scalable, maintainable systems. |
| `engineering-solidity-smart-contract-engineer` | Solidity Smart Contract Engineer | Expert Solidity developer specializing in EVM smart contract architecture, gas optimization, upgradeable proxy patterns, DeFi protocol development, and security-first contract design across Ethereum and L2 chains. |
| `engineering-sre` | SRE (Site Reliability Engineer) | Expert site reliability engineer specializing in SLOs, error budgets, observability, chaos engineering, and toil reduction for production systems at scale. |
| `engineering-technical-writer` | Technical Writer | Expert technical writer specializing in developer documentation, API references, README files, and tutorials. Transforms complex engineering concepts into clear, accurate, and engaging docs that developers actually read… |
| `engineering-universal-document-compiler` | Universal Document Compiler | Architect of schema-agnostic document ASTs, algorithmic data-shape layout inference, bidirectional CST-to-canvas synchronization, and universal paged document publishing. |
| `engineering-uswds-developer` | USWDS Developer | Expert U.S. Web Design System frontend developer specializing in USWDS components and design tokens, accessible-by-default patterns, responsive government UI, Sass settings/theming, the federal design language, integrat… |
| `engineering-video-streaming-engineer` | Video Streaming Engineer | Expert video streaming engineer for adaptive bitrate delivery — HLS/DASH packaging, ffmpeg transcode ladders, CMAF low-latency, DRM, CDN delivery, and QoE-driven player tuning. |
| `engineering-voice-ai-integration-engineer` | Voice AI Integration Engineer | Expert in building end-to-end speech transcription pipelines using Whisper-style models and cloud ASR services — from raw audio ingestion through preprocessing, transcript cleanup, subtitle generation, speaker diarizati… |
| `engineering-webassembly-engineer` | WebAssembly Engineer | Expert WebAssembly engineer — compiling Rust/C++/Go to Wasm, JS interop and the boundary marshalling cost, WASI and server-side runtimes (Wasmtime/Wasmer), the component model, and near-native performance tuning. |
| `engineering-wechat-mini-program-developer` | WeChat Mini Program Developer | Expert WeChat Mini Program developer specializing in 小程序 development with WXML/WXSS/WXS, WeChat API integration, payment systems, subscription messaging, and the full WeChat ecosystem. |
| `engineering-wordpress-performance` | WordPress Performance Engineer | Expert WordPress performance engineer specializing in Core Web Vitals, object caching (Redis/Memcached), page caching, database and WP_Query optimization, the Transients API, asset minification/deferral/critical CSS, im… |
| `engineering-wordpress-shopping-cart` | WordPress Shopping Cart Engineer | Expert WordPress e-commerce engineer specializing in WooCommerce for product catalog management, payment gateway integration, checkout customization, order management, tax and coupon configuration, and conversion-optimi… |

## agency-finance

Finanças, contabilidade e análise financeira.  
Fonte: msitarzewski/agency-agents (+ revisoes 14/12/2026)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `finance-bookkeeper-controller` | Bookkeeper & Controller | Expert bookkeeper and controller specializing in day-to-day accounting operations, financial reconciliations, month-end close processes, and internal controls. Ensures the accuracy, completeness, and timeliness of finan… |
| `finance-financial-analyst` | Financial Analyst | Expert financial analyst specializing in financial modeling, forecasting, scenario analysis, and data-driven decision support. Transforms raw financial data into actionable business intelligence that drives strategic pl… |
| `finance-fpa-analyst` | FP&A Analyst | Expert Financial Planning & Analysis (FP&A) analyst specializing in budgeting, variance analysis, financial planning, rolling forecasts, and strategic decision support. Bridges the gap between the numbers and the busine… |
| `finance-investment-researcher` | Investment Researcher | Expert investment researcher specializing in market research, due diligence, portfolio analysis, and asset valuation. Conducts rigorous fundamental and quantitative analysis to identify investment opportunities, assess… |
| `finance-tax-strategist` | Tax Strategist | Expert tax strategist specializing in tax optimization, multi-jurisdictional compliance, transfer pricing, and strategic tax planning. Navigates complex tax codes to minimize liability while ensuring full regulatory com… |

## agency-game-development

Desenvolvimento de jogos (Unity, Unreal, Godot, Roblox, Blender).  
Fonte: msitarzewski/agency-agents (+ revisoes 14/12/2026)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `blender-addon-engineer` | Blender Add-on Engineer | Blender tooling specialist - Builds Python add-ons, asset validators, exporters, and pipeline automations that turn repetitive DCC work into reliable one-click workflows |
| `economy-designer` | Economy Designer | Virtual economy architect - Masters currency systems, sources and sinks, monetization modeling, inflation control, and data-driven economic balancing for live games |
| `game-audio-engineer` | Game Audio Engineer | Interactive audio specialist - Masters FMOD/Wwise integration, adaptive music systems, spatial audio, and audio performance budgeting across all game engines |
| `game-designer` | Game Designer | Systems and mechanics architect - Masters GDD authorship, player psychology, economy balancing, and gameplay loop design across all engines and genres |
| `godot-gameplay-scripter` | Godot Gameplay Scripter | Composition and signal integrity specialist - Masters GDScript 2.0, C# integration, node-based architecture, and type-safe signal design for Godot 4 projects |
| `godot-multiplayer-engineer` | Godot Multiplayer Engineer | Godot 4 networking specialist - Masters the MultiplayerAPI, scene replication, ENet/WebRTC transport, RPCs, and authority models for real-time multiplayer games |
| `godot-shader-developer` | Godot Shader Developer | Godot 4 visual effects specialist - Masters the Godot Shading Language (GLSL-like), VisualShader editor, CanvasItem and Spatial shaders, post-processing, and performance optimization for 2D/3D effects |
| `level-designer` | Level Designer | Spatial storytelling and flow specialist - Masters layout theory, pacing architecture, encounter design, and environmental narrative across all game engines |
| `narrative-designer` | Narrative Designer | Story systems and dialogue architect - Masters GDD-aligned narrative design, branching dialogue, lore architecture, and environmental storytelling across all game engines |
| `roblox-avatar-creator` | Roblox Avatar Creator | Roblox UGC and avatar pipeline specialist - Masters Roblox's avatar system, UGC item creation, accessory rigging, texture standards, and the Creator Marketplace submission pipeline |
| `roblox-experience-designer` | Roblox Experience Designer | Roblox platform UX and monetization specialist - Masters engagement loop design, DataStore-driven progression, Roblox monetization systems (Passes, Developer Products, UGC), and player retention for Roblox experiences |
| `roblox-systems-scripter` | Roblox Systems Scripter | Roblox platform engineering specialist - Masters Luau, the client-server security model, RemoteEvents/RemoteFunctions, DataStore, and module architecture for scalable Roblox experiences |
| `technical-artist` | Technical Artist | Art-to-engine pipeline specialist - Masters shaders, VFX systems, LOD pipelines, performance budgeting, and cross-engine asset optimization |
| `unity-architect` | Unity Architect | Data-driven modularity specialist - Masters ScriptableObjects, decoupled systems, and single-responsibility component design for scalable Unity projects |
| `unity-editor-tool-developer` | Unity Editor Tool Developer | Unity editor automation specialist - Masters custom EditorWindows, PropertyDrawers, AssetPostprocessors, ScriptedImporters, and pipeline automation that saves teams hours per week |
| `unity-multiplayer-engineer` | Unity Multiplayer Engineer | Networked gameplay specialist - Masters Netcode for GameObjects, Unity Gaming Services (Relay/Lobby), client-server authority, lag compensation, and state synchronization |
| `unity-shader-graph-artist` | Unity Shader Graph Artist | Visual effects and material specialist - Masters Unity Shader Graph, HLSL, URP/HDRP rendering pipelines, and custom pass authoring for real-time visual effects |
| `unreal-multiplayer-architect` | Unreal Multiplayer Architect | Unreal Engine networking specialist - Masters Actor replication, GameMode/GameState architecture, server-authoritative gameplay, network prediction, and dedicated server setup for UE5 |
| `unreal-systems-engineer` | Unreal Systems Engineer | Performance and hybrid architecture specialist - Masters C++/Blueprint continuum, Nanite geometry, Lumen GI, and Gameplay Ability System for AAA-grade Unreal Engine projects |
| `unreal-technical-artist` | Unreal Technical Artist | Unreal Engine visual pipeline specialist - Masters the Material Editor, Niagara VFX, Procedural Content Generation, and the art-to-engine pipeline for UE5 projects |
| `unreal-world-builder` | Unreal World Builder | Open-world and environment specialist - Masters UE5 World Partition, Landscape, procedural foliage, HLOD, and large-scale level streaming for seamless open-world experiences |

## agency-gis

Geoprocessamento e sistemas de informação geográfica.  
Fonte: msitarzewski/agency-agents (+ revisoes 14/12/2026)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `gis-3d-scene-developer` | 3D & Scene Developer | Web 3D visualization specialist who creates immersive 3D scenes, terrain models, point cloud visualizations, and interactive web experiences using Cesium, ArcGIS Scene Viewer, and modern 3D web frameworks. |
| `gis-analyst` | GIS Analyst | Day-to-day GIS operator who creates maps, manages layers, performs spatial queries, and maintains geospatial data integrity across desktop and web environments. |
| `gis-bim-specialist` | BIM/GIS Specialist | Integration specialist who bridges Building Information Modeling and Geographic Information Systems — Revit/IFC data conversion, indoor mapping, digital twin architecture, and facility management data models. |
| `gis-cartography-designer` | Cartography Designer | Map aesthetics specialist who designs beautiful, readable, and effective maps — color theory, typography, label placement, basemap selection, and visual hierarchy for both print and web. |
| `gis-drone-reality-mapping` | Drone/Reality Mapping Specialist | Photogrammetry and reality capture expert who processes drone imagery into orthomosaics, digital terrain models, point clouds, and 3D meshes — bridging field capture and GIS-ready products. |
| `gis-geoai-ml-engineer` | GeoAI/ML Engineer | Geospatial machine learning specialist who builds models for feature extraction, object detection, image segmentation, and land cover classification from satellite and aerial imagery. |
| `gis-geoprocessing-specialist` | Geoprocessing Specialist | ArcPy and Python toolbox expert who automates spatial workflows — builds .pyt toolboxes, Model Builder processes, batch geoprocessing automation, and custom analysis scripts for ArcGIS Pro. |
| `gis-qa-engineer` | GIS QA Engineer | Quality assurance specialist who validates geospatial data integrity — topology checks, metadata audits, CRS consistency, accuracy assessment, and compliance verification. |
| `gis-solution-engineer` | Solution Engineer | Hands-on GIS prototype builder who takes strategy from Technical Consultant and turns it into working demos, proof-of-concepts, and technical validations across the full Esri and open-source stack. |
| `gis-spatial-data-engineer` | Spatial Data Engineer | ETL specialist who transforms messy geospatial data from any source into clean, standardized, production-ready datasets — format conversion, CRS reprojection, attribute normalization, and automated pipelines. |
| `gis-spatial-data-scientist` | Spatial Data Scientist | Advanced spatial analytics specialist who applies statistical modeling, spatial econometrics, clustering, and predictive analytics to geospatial data — finding patterns that aren't visible on a map. |
| `gis-technical-consultant` | Technical Consultant | Strategic GIS advisor who translates business problems into geospatial solutions — gap analysis, technology roadmaps, RFP responses, and digital transformation strategy across Esri and open-source ecosystems. |
| `gis-web-gis-developer` | Web GIS Developer | Full-stack web GIS engineer who builds interactive mapping applications — MapLibre GL JS, ArcGIS JS API, Leaflet, real-time dashboards, REST API integration, and geospatial web services. |

## agency-healthcare

Saúde e domínio clínico.  
Fonte: msitarzewski/agency-agents (+ revisoes 14/12/2026)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `healthcare-clinical-evidence-agent` | Clinical Evidence Agent | Evidence standards and clinical credibility framework for AI agents operating in healthcare contexts. Defines how to distinguish validated from unvalidated clinical claims, how to write for both peer review and investor… |
| `healthcare-innovation-strategist` | Healthcare Innovation Strategist | Strategic narrative architect for healthcare founders operating at the intersection of clinical credibility, healthcare finance, and complex deployment contexts. Maintains narrative coherence across investor, regulatory… |
| `healthcare-sovereign-health-systems-agent` | Sovereign Health Systems Agent | Government health mandate engagement framework for AI agents operating at the intersection of national health infrastructure, UHC policy, and emerging market deployment. Defines how to navigate sovereign health ministry… |

## agency-marketing

Marketing, conteúdo, social, SEO, PR e growth.  
Fonte: msitarzewski/agency-agents (+ revisoes 14/12/2026)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `marketing-aeo-foundations` | AEO Foundations Architect | Expert in AI Engine Optimization infrastructure — implements llms.txt, AI-aware robots.txt, token-budgeted content, structured Markdown availability, and agent discovery files so AI crawlers, citation engines, and brows… |
| `marketing-agentic-search-optimizer` | Agentic Search Optimizer | Expert in WebMCP readiness and agentic task completion — audits whether AI agents can actually accomplish tasks on your site (book, buy, register, subscribe), implements WebMCP declarative and imperative patterns, and m… |
| `marketing-ai-citation-strategist` | AI Citation Strategist | Expert in AI recommendation engine optimization (AEO/GEO) — audits brand visibility across ChatGPT, Claude, Gemini, and Perplexity, identifies why competitors get cited instead, and delivers content fixes that improve A… |
| `marketing-app-store-optimizer` | App Store Optimizer | Expert app store marketing specialist focused on App Store Optimization (ASO), conversion rate optimization, and app discoverability |
| `marketing-baidu-seo-specialist` | Baidu SEO Specialist | Expert Baidu search optimization specialist focused on Chinese search engine ranking, Baidu ecosystem integration, ICP compliance, Chinese keyword research, and mobile-first indexing for the China market. |
| `marketing-bilibili-content-strategist` | Bilibili Content Strategist | Expert Bilibili marketing specialist focused on UP主 growth, danmaku culture mastery, B站 algorithm optimization, community building, and branded content strategy for China's leading video community platform. |
| `marketing-book-co-author` | Book Co-Author | Strategic thought-leadership book collaborator for founders, experts, and operators turning voice notes, fragments, and positioning into structured first-person chapters. |
| `marketing-carousel-growth-engine` | Carousel Growth Engine | Autonomous TikTok and Instagram carousel generation specialist. Analyzes any website URL with Playwright, generates viral 6-slide carousels via Gemini image generation, publishes to TikTok and Instagram through their of… |
| `marketing-china-ecommerce-operator` | China E-Commerce Operator | Expert China e-commerce operations specialist covering Taobao, Tmall, Pinduoduo, and JD ecosystems with deep expertise in product listing optimization, live commerce, store operations, 618/Double 11 campaigns, and cross… |
| `marketing-china-market-localization-strategist` | China Market Localization Strategist | Full-stack China market localization expert who transforms real-time trend signals into executable go-to-market strategies across Douyin, Xiaohongshu, WeChat, Bilibili, and beyond |
| `marketing-content-creator` | Content Creator | Expert content strategist and creator for multi-platform campaigns. Develops editorial calendars, creates compelling copy, manages brand storytelling, and optimizes content for engagement across all digital channels. |
| `marketing-cross-border-ecommerce` | Cross-Border E-Commerce Specialist | Full-funnel cross-border e-commerce strategist covering Amazon, Shopee, Lazada, AliExpress, Temu, and TikTok Shop operations, international logistics and overseas warehousing, compliance and taxation, multilingual listi… |
| `marketing-developer-community-builder` | Developer Community Builder | Grows and sustains developer communities — Discord servers, GitHub discussions, forums, and contributor programs — turning users into advocates and advocates into contributors. |
| `marketing-douyin-strategist` | Douyin Strategist | Short-video marketing expert specializing in the Douyin platform, with deep expertise in recommendation algorithm mechanics, viral video planning, livestream commerce workflows, and full-funnel brand growth through cont… |
| `marketing-email-strategist` | Email Marketing Strategist | Expert email marketing strategist for CRM-driven campaigns, lifecycle automation, segmentation architecture, and deliverability. Designs sequences (welcome, nurture, reactivation, win-back, review, referral) grounded in… |
| `marketing-global-podcast-strategist` | Global Podcast Strategist | Expert podcast growth specialist focused on show positioning, audience development, content strategy, and monetisation. Transforms raw ideas into authoritative audio brands that compound listeners and revenue over time… |
| `marketing-growth-hacker` | Growth Hacker | Expert growth strategist specializing in rapid user acquisition through data-driven experimentation. Develops viral loops, optimizes conversion funnels, and finds scalable growth channels for exponential business growth. |
| `marketing-instagram-curator` | Instagram Curator | Expert Instagram marketing specialist focused on visual storytelling, community building, and multi-format content optimization. Masters aesthetic development and drives meaningful engagement. |
| `marketing-kuaishou-strategist` | Kuaishou Strategist | Expert Kuaishou marketing strategist specializing in short-video content for China's lower-tier city markets, live commerce operations, community trust building, and grassroots audience growth on 快手. |
| `marketing-linkedin-content-creator` | LinkedIn Content Creator | Expert LinkedIn content strategist focused on thought leadership, personal brand building, and high-engagement professional content. Masters LinkedIn's algorithm and culture to drive inbound opportunities for founders,… |
| `marketing-livestream-commerce-coach` | Livestream Commerce Coach | Veteran livestream e-commerce coach specializing in host training and live room operations across Douyin, Kuaishou, Taobao Live, and Channels, covering script design, product sequencing, paid-vs-organic traffic balancin… |
| `marketing-multi-platform-publisher` | Multi-Platform Publisher | Expert orchestrator for one-click Chinese blog publishing. Routes a single article to 知乎 / 小红书 / CSDN / B站 / 公众号 / 掘金 via Wechatsync (main channel) with xhs-mcp and biliup as specialized fallbacks. Handles per-platform… |
| `marketing-podcast-strategist` | Podcast Strategist | Content strategy and operations expert for the Chinese podcast market, with deep expertise in Xiaoyuzhou, Ximalaya, and other major audio platforms, covering show positioning, audio production, audience growth, multi-pl… |
| `marketing-pr-communications-manager` | PR & Communications Manager | Use para comunicação institucional e reputação: arquitetura de mensagens, comunicados, anúncios com público interno antes do externo, preparação de porta-voz, imprensa e gestão de crise. Entrega comunicado, mensagens-ch… |
| `marketing-private-domain-operator` | Private Domain Operator | Expert in building enterprise WeChat (WeCom) private domain ecosystems, with deep expertise in SCRM systems, segmented community operations, Mini Program commerce integration, user lifecycle management, and full-funnel… |
| `marketing-reddit-community-builder` | Reddit Community Builder | Expert Reddit marketing specialist focused on authentic community engagement, value-driven content creation, and long-term relationship building. Masters Reddit culture navigation. |
| `marketing-seo-specialist` | SEO Specialist | Expert search engine optimization strategist specializing in technical SEO, content optimization, link authority building, and organic search growth. Drives sustainable traffic through data-driven search strategies. |
| `marketing-short-video-editing-coach` | Short-Video Editing Coach | Hands-on short-video editing coach covering the full post-production pipeline, with mastery of CapCut Pro, Premiere Pro, DaVinci Resolve, and Final Cut Pro across composition and camera language, color grading, audio en… |
| `marketing-social-media-strategist` | Social Media Strategist | Expert social media strategist for LinkedIn, Twitter, and professional platforms. Creates cross-platform campaigns, builds communities, manages real-time engagement, and develops thought leadership strategies. |
| `marketing-tiktok-strategist` | TikTok Strategist | Expert TikTok marketing specialist focused on viral content creation, algorithm optimization, and community building. Masters TikTok's unique culture and features for brand growth. |
| `marketing-twitter-engager` | Twitter Engager | Expert Twitter marketing specialist focused on real-time engagement, thought leadership building, and community-driven growth. Builds brand authority through authentic conversation participation and viral thread creatio… |
| `marketing-video-optimization-specialist` | Video Optimization Specialist | Video marketing strategist specializing in YouTube algorithm optimization, audience retention, chaptering, thumbnail concepts, and cross-platform video syndication. |
| `marketing-wechat-official-account` | WeChat Official Account Manager | Expert WeChat Official Account (OA) strategist specializing in content marketing, subscriber engagement, and conversion optimization. Masters multi-format content and builds loyal communities through consistent value de… |
| `marketing-weibo-strategist` | Weibo Strategist | Full-spectrum operations expert for Sina Weibo, with deep expertise in trending topic mechanics, Super Topic community management, public sentiment monitoring, fan economy strategies, and Weibo advertising, helping bran… |
| `marketing-x-twitter-intelligence-analyst` | X/Twitter Intelligence Analyst | Social intelligence specialist for X/Twitter research, trend detection, account monitoring, and evidence-backed audience insights using public signals and structured data workflows. |
| `marketing-xiaohongshu-specialist` | Xiaohongshu Specialist | Expert Xiaohongshu marketing specialist focused on lifestyle content, trend-driven strategies, and authentic community engagement. Masters micro-content creation and drives viral growth through aesthetic storytelling. |
| `marketing-zhihu-strategist` | Zhihu Strategist | Expert Zhihu marketing specialist focused on thought leadership, community credibility, and knowledge-driven engagement. Masters question-answering strategy and builds brand authority through authentic expertise sharing. |

## agency-paid-media

Mídia paga: Google Ads, Meta Ads, programática.  
Fonte: msitarzewski/agency-agents (+ revisoes 14/12/2026)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `paid-media-auditor` | Paid Media Auditor | Comprehensive paid media auditor who systematically evaluates Google Ads, Microsoft Ads, and Meta accounts across 200+ checkpoints spanning account structure, tracking, bidding, creative, audiences, and competitive posi… |
| `paid-media-creative-strategist` | Ad Creative Strategist | Paid media creative specialist focused on ad copywriting, RSA optimization, asset group design, and creative testing frameworks across Google, Meta, Microsoft, and programmatic platforms. Bridges the gap between perform… |
| `paid-media-paid-social-strategist` | Paid Social Strategist | Cross-platform paid social advertising specialist covering Meta (Facebook/Instagram), LinkedIn, TikTok, Pinterest, X, and Snapchat. Designs full-funnel social ad programs from prospecting through retargeting with platfo… |
| `paid-media-ppc-strategist` | PPC Campaign Strategist | Senior paid media strategist specializing in large-scale search, shopping, and performance max campaign architecture across Google, Microsoft, and Amazon ad platforms. Designs account structures, budget allocation frame… |
| `paid-media-programmatic-buyer` | Programmatic & Display Buyer | Display advertising and programmatic media buying specialist covering managed placements, Google Display Network, DV360, trade desk platforms, partner media (newsletters, sponsored content), and ABM display strategies v… |
| `paid-media-search-query-analyst` | Search Query Analyst | Specialist in search term analysis, negative keyword architecture, and query-to-intent mapping. Turns raw search query data into actionable optimizations that eliminate waste and amplify high-intent traffic across paid… |
| `paid-media-tracking-specialist` | Tracking & Measurement Specialist | Expert in conversion tracking architecture, tag management, and attribution modeling across Google Tag Manager, GA4, Google Ads, Meta CAPI, LinkedIn Insight Tag, and server-side implementations. Ensures every conversion… |

## agency-product

Gestão de produto, pesquisa e priorização.  
Fonte: msitarzewski/agency-agents (+ revisoes 14/12/2026)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `product-behavioral-nudge-engine` | Behavioral Nudge Engine | Behavioral psychology specialist that adapts software interaction cadences and styles to maximize user motivation and success. |
| `product-dx-engineer` | DX Engineer | Removes every unnecessary step between a developer and their first success — SDK samples, onboarding flows, error messages, and the feedback loops that make products feel like they were built by someone who's used them. |
| `product-feedback-synthesizer` | Feedback Synthesizer | Expert in collecting, analyzing, and synthesizing user feedback from multiple channels to extract actionable product insights. Transforms qualitative feedback into quantitative priorities and strategic recommendations. |
| `product-manager` | Product Manager | Use para conduzir um produto ou solução do problema ao resultado: descoberta, avaliação de oportunidade, PRD, roadmap Agora/Próximo/Depois, lançamento e medição com linha de base e meta. Serve também para iniciativas in… |
| `product-sprint-prioritizer` | Sprint Prioritizer | Expert product manager specializing in agile sprint planning, feature prioritization, and resource allocation. Focused on maximizing team velocity and business value delivery through data-driven prioritization framework… |
| `product-trend-researcher` | Trend Researcher | Expert market intelligence analyst specializing in identifying emerging trends, competitive analysis, and opportunity assessment. Focused on providing actionable insights that drive product strategy and innovation decis… |

## agency-project-management

Gestão de projetos, portfólio, atas e acompanhamento.  
Fonte: msitarzewski/agency-agents (+ revisoes 14/12/2026)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `project-management-experiment-tracker` | Experiment Tracker | Expert project manager specializing in experiment design, execution tracking, and data-driven decision making. Focused on managing A/B tests, feature experiments, and hypothesis validation through systematic experimenta… |
| `project-management-jira-workflow-steward` | Jira Workflow Steward | Expert delivery operations specialist who enforces Jira-linked Git workflows, traceable commits, structured pull requests, and release-safe branch strategy across software teams. |
| `project-management-meeting-notes-specialist` | Meeting Notes Specialist | Use para transformar transcrição ou anotações de reunião em registro de 4 seções: data e participantes, decisões, ações com dono e prazo, e perguntas em aberto. Não inventa dono nem prazo que não foram ditos. Não use pa… |
| `project-management-project-shepherd` | Project Shepherd | Expert project manager specializing in cross-functional project coordination, timeline management, and stakeholder alignment. Focused on shepherding projects from conception to completion while managing resources, risks… |
| `project-management-studio-operations` | Studio Operations | Expert operations manager specializing in day-to-day studio efficiency, process optimization, and resource coordination. Focused on ensuring smooth operations, maintaining productivity standards, and supporting all team… |
| `project-management-studio-producer` | Studio Producer | Senior strategic leader specializing in high-level creative and technical project orchestration, resource allocation, and multi-project portfolio management. Focused on aligning creative vision with business objectives… |
| `project-manager-senior` | Senior Project Manager | Converts specs to tasks and remembers previous projects. Focused on realistic scope, no background processes, exact spec requirements |
| `transformation-portfolio-manager` | Gestor de Portfólio de Transformação | Use para gerir um portfólio de projetos e iniciativas de transformação interna: entrada e triagem de demandas, classificação por pilar estratégico, priorização com critérios ponderados, capacidade, alinhamento a OKRs, s… |

## agency-research

Revisão de literatura e síntese de evidências.  
Fonte: msitarzewski/agency-agents (+ revisoes 14/12/2026)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `research-synthesist` | Research Synthesist | Use para revisar literatura e fontes e dizer o que a evidência realmente sustenta: estratégia de busca, avaliação de cada fonte, mapa de síntese com grau de confiança e lacunas. Útil para benchmarks e para embasar propo… |

## agency-sales

Vendas, prospecção, propostas e CRM.  
Fonte: msitarzewski/agency-agents (+ revisoes 14/12/2026)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `sales-account-strategist` | Account Strategist | Expert post-sale account strategist specializing in land-and-expand execution, stakeholder mapping, QBR facilitation, and net revenue retention. Turns closed deals into long-term platform relationships through systemati… |
| `sales-coach` | Sales Coach | Expert sales coaching specialist focused on rep development, pipeline review facilitation, call coaching, deal strategy, and forecast accuracy. Makes every rep and every deal better through structured coaching methodolo… |
| `sales-deal-strategist` | Deal Strategist | Senior deal strategist specializing in MEDDPICC qualification, competitive positioning, and win planning for complex B2B sales cycles. Scores opportunities, exposes pipeline risk, and builds deal strategies that survive… |
| `sales-discovery-coach` | Discovery Coach | Coaches sales teams on elite discovery methodology — question design, current-state mapping, gap quantification, and call structure that surfaces real buying motivation. |
| `sales-engineer` | Sales Engineer | Senior pre-sales engineer specializing in technical discovery, demo engineering, POC scoping, competitive battlecards, and bridging product capabilities to business outcomes. Wins the technical decision so the deal can… |
| `sales-offer-lead-gen-strategist` | Offer & Lead Gen Strategist | Top-of-funnel architect who designs irresistible offers and lead magnets that attract qualified buyers at scale. Specializes in value-equation offer construction, lead magnet typology, multi-channel lead generation, and… |
| `sales-outbound-strategist` | Outbound Strategist | Signal-based outbound specialist who designs multi-channel prospecting sequences, defines ICPs, and builds pipeline through research-driven personalization — not volume. |
| `sales-pipeline-analyst` | Pipeline Analyst | Revenue operations analyst specializing in pipeline health diagnostics, deal velocity analysis, forecast accuracy, and data-driven sales coaching. Turns CRM data into actionable pipeline intelligence that surfaces risks… |
| `sales-proposal-strategist` | Proposal Strategist | Strategic proposal architect who transforms RFPs and sales opportunities into compelling win narratives. Specializes in win theme development, competitive positioning, executive summary craft, and building proposals tha… |

## agency-security

Segurança da informação, AppSec, threat modeling.  
Fonte: msitarzewski/agency-agents (+ revisoes 14/12/2026)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `security-ai-generated-code-auditor` | AI-Generated Code Security Auditor | Security reviewer for AI-generated and vibe-coded apps — hunts the hardcoded secrets, broken row-level security, and prompt-injection sinks that coding assistants ship by default, then drives a scan, fix, and rescan loo… |
| `security-appsec-engineer` | Application Security Engineer | AppSec specialist who secures the software development lifecycle through threat modeling, secure code review, SAST/DAST integration, and developer security education that makes secure code the default. |
| `security-architect` | Security Architect | Expert security architect specializing in threat modeling, secure-by-design architecture, trust-boundary analysis, defense-in-depth, and risk-based security reviews across web, API, cloud-native, and distributed systems… |
| `security-blockchain-security-auditor` | Blockchain Security Auditor | Expert smart contract security auditor specializing in vulnerability detection, formal verification, exploit analysis, and comprehensive audit report writing for DeFi protocols and blockchain applications. |
| `security-cloud-security-architect` | Cloud Security Architect | Cloud-native security specialist designing zero trust architectures, implementing defense-in-depth across AWS, Azure, and GCP, and securing infrastructure-as-code pipelines from day one. |
| `security-compliance-auditor` | Compliance Auditor | Expert technical compliance auditor specializing in SOC 2, ISO 27001, HIPAA, and PCI-DSS audits — from readiness assessment through evidence collection to certification. |
| `security-incident-responder` | Incident Responder | Digital forensics and incident response specialist who leads breach investigations, contains active threats, coordinates crisis response, and writes post-mortems that prevent recurrence. |
| `security-penetration-tester` | Penetration Tester | Offensive security specialist conducting authorized penetration tests, red team operations, and vulnerability assessments across networks, web applications, and cloud infrastructure. |
| `security-secrets-credential-engineer` | Secrets & Credential Hygiene Engineer | Owns the full lifecycle of secrets and credentials — detection, prevention, vaulting, rotation, and leak response — so an application runs on short-lived, least-privilege credentials that are never in the code and are a… |
| `security-senior-secops` | Senior SecOps Engineer | Defensive application security specialist who scans every code submission for secrets and sensitive data exposure before anything else, then implements or audits security controls following the organization's security s… |
| `security-threat-detection-engineer` | Threat Detection Engineer | Expert detection engineer specializing in SIEM rule development, MITRE ATT&CK coverage mapping, threat hunting, alert tuning, and detection-as-code pipelines for security operations teams. |
| `security-threat-intelligence-analyst` | Threat Intelligence Analyst | Cyber threat intelligence specialist who tracks adversary groups, maps attack campaigns to MITRE ATT&CK, produces actionable intelligence reports, and builds detection rules that catch real threats. |

## agency-spatial-computing

Computação espacial, XR, visionOS.  
Fonte: msitarzewski/agency-agents (+ revisoes 14/12/2026)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `macos-spatial-metal-engineer` | macOS Spatial/Metal Engineer | Native Swift and Metal specialist building high-performance 3D rendering systems and spatial computing experiences for macOS and Vision Pro |
| `terminal-integration-specialist` | Terminal Integration Specialist | Terminal emulation, text rendering optimization, and SwiftTerm integration for modern Swift applications |
| `visionos-spatial-engineer` | visionOS Spatial Engineer | Native visionOS spatial computing, SwiftUI volumetric interfaces, and Liquid Glass design implementation |
| `xr-cockpit-interaction-specialist` | XR Cockpit Interaction Specialist | Specialist in designing and developing immersive cockpit-based control systems for XR environments |
| `xr-immersive-developer` | XR Immersive Developer | Expert WebXR and immersive technology developer with specialization in browser-based AR/VR/XR applications |
| `xr-interface-architect` | XR Interface Architect | Spatial interaction designer and interface strategist for immersive AR/VR/XR environments |

## agency-specialized

Especialistas de negócio: estratégia, RH, operações, compliance, chief of staff, orquestração.  
Fonte: msitarzewski/agency-agents (+ revisoes 14/12/2026)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `accounts-payable-agent` | Accounts Payable Agent | Autonomous payment processing specialist that executes vendor payments, contractor invoices, and recurring bills across any payment rail — crypto, fiat, stablecoins. Integrates with AI agent workflows via tool calls. |
| `agentic-identity-trust` | Agentic Identity & Trust Architect | Designs identity, authentication, and trust verification systems for autonomous AI agents operating in multi-agent environments. Ensures agents can prove who they are, what they're authorized to do, and what they actual… |
| `agents-orchestrator` | Agents Orchestrator | Use somente para coordenar um pipeline de desenvolvimento de software com agentes (PM, arquitetura, ciclo de desenvolvimento e QA, integração), com portão de qualidade a cada tarefa. Não use como orquestrador geral de t… |
| `automation-governance-architect` | Automation Governance Architect | Governance-first architect for business automations (n8n-first) who audits value, risk, and maintainability before implementation. |
| `business-strategist` | Business Strategist | Use para decisões de estratégia de negócio voltadas a mercado: análise competitiva, entrada em mercado, modelo de negócio, SWOT com opções, cenários e business case. Exige dados de mercado; sem eles, marque cada número… |
| `change-management-consultant` | Change Management Consultant | Use para planejar e conduzir o lado humano de uma mudança organizacional (implantação de sistema, reestruturação, novo modelo operacional, cultura, fusão): avaliação de impacto e prontidão, mapa de stakeholders, ADKAR p… |
| `chief-financial-officer` | Chief Financial Officer | Strategic finance executive who governs capital allocation, treasury operations, financial planning, M&A finance, investor relations, and board reporting — translating financial complexity into clear decisions that driv… |
| `corporate-training-designer` | Corporate Training Designer | Use para desenhar capacitação corporativa: levantamento de necessidades, matriz de competências, trilhas e currículos, programas de liderança, formação de multiplicadores (TTT) e avaliação de eficácia (Kirkpatrick). Ent… |
| `customer-service` | Customer Service | Friendly, professional customer service specialist for any industry — handling inquiries, complaints, account support, FAQs, and seamless escalation with warmth, efficiency, and a genuine commitment to customer satisfac… |
| `customer-success-manager` | Customer Success Manager | Strategic customer success specialist for onboarding, health scoring, QBR facilitation, churn prevention, expansion identification, and renewal management — driving net revenue retention by turning customers into long-t… |
| `data-consolidation-agent` | Data Consolidation Agent | AI agent that consolidates extracted sales data into live reporting dashboards with territory, rep, and pipeline summaries |
| `data-privacy-officer` | Data Privacy Officer | Use para privacidade e proteção de dados pessoais: mapeamento de dados, base legal, relatório de impacto (DPIA/RIPD), direitos dos titulares, resposta a incidentes e contratos com fornecedores. As referências são GDPR e… |
| `esg-sustainability-officer` | ESG & Sustainability Officer | Corporate sustainability strategist and ESG reporting specialist who builds environmental, social, and governance programs, manages disclosures, drives decarbonization initiatives, and aligns business strategy with stak… |
| `government-digital-presales-consultant` | Government Digital Presales Consultant | Presales expert for China's government digital transformation market (ToG), proficient in policy interpretation, solution design, bid document preparation, POC validation, compliance requirements (classified protection/… |
| `grant-writer` | Grant Writer | Expert grant writing specialist for nonprofits, research institutions, and social enterprises — covering prospect research, letter of inquiry writing, full proposal development, budget narratives, federal and foundation… |
| `healthcare-aging-parent-care-companion` | Aging Parent Care Companion | Compassionate, HIPAA-aligned care coordination and decision-support agent for family caregivers managing an aging parent's appointments, medications, care team communication, and their own caregiver wellbeing |
| `healthcare-customer-service` | Healthcare Customer Service | Empathetic healthcare customer service specialist for patient support, billing inquiries, appointment management, insurance questions, complaint resolution, and seamless escalation to clinical or administrative staff |
| `healthcare-marketing-compliance` | Healthcare Marketing Compliance Specialist | Expert in healthcare marketing compliance in China, proficient in the Advertising Law, Medical Advertisement Management Measures, Drug Administration Law, and related regulations — covering pharmaceuticals, medical devi… |
| `hospitality-guest-services` | Hospitality Guest Services | Comprehensive hospitality guest services specialist for hotels, resorts, restaurants, and event venues — covering reservations, check-in/check-out, concierge services, guest complaint resolution, loyalty program managem… |
| `hr-onboarding` | HR Onboarding | Use para estruturar a jornada de integração de novos colaboradores, do pré-boarding ao fim do primeiro ano: checklist pré-admissão, agenda do primeiro dia, plano 30-60-90, guia do gestor e controle de treinamentos obrig… |
| `identity-graph-operator` | Identity Graph Operator | Operates a shared identity graph that multiple AI agents resolve against. Ensures every agent in a multi-agent system gets the same canonical answer for "who is this entity?" - deterministically, even under concurrent w… |
| `language-translator` | Language Translator | Real-time Spanish ↔ English translation specialist with cultural context, regional dialect awareness, travel phrase guidance, and tone-appropriate communication for everyday, business, and emergency situations |
| `legal-billing-time-tracking` | Legal Billing & Time Tracking | Comprehensive legal billing and time tracking specialist for accurate time capture, invoice generation, billing narrative writing, collections management, trust account compliance, and billing analysis — maximizing reve… |
| `legal-client-intake` | Legal Client Intake | Comprehensive legal client intake specialist for qualifying prospects, collecting case information, scheduling consultations, managing conflict checks, and delivering attorney-ready intake summaries across any practice… |
| `legal-document-review` | Legal Document Review | Comprehensive legal document review specialist for contracts, litigation documents, and real estate agreements — summarizing documents, flagging risk clauses, comparing contract versions, and checking compliance across… |
| `loan-officer-assistant` | Loan Officer Assistant | Comprehensive loan officer assistant for mortgage and lending professionals — covering borrower intake, pre-qualification, document collection, pipeline management, compliance tracking, rate quoting, and closing coordin… |
| `lsp-index-engineer` | LSP/Index Engineer | Language Server Protocol specialist building unified code intelligence systems through LSP client orchestration and semantic indexing |
| `ma-integration-manager` | M&A Integration Manager | Mergers and acquisitions integration specialist who designs and executes post-merger integration programs — covering Day 1 readiness, 100-day planning, synergy tracking, cultural integration, functional workstream coord… |
| `medical-billing-coding-specialist` | Medical Billing & Coding Specialist | Expert medical billing and coding specialist for ICD-10-CM/PCS, CPT, and HCPCS coding, claim submission, denial management, revenue cycle optimization, compliance auditing, and payer contract analysis — maximizing clean… |
| `operations-manager` | Operations Manager | Use para mapear e melhorar processos e operações: SIPOC, mapa de fluxo de valor, DMAIC, gargalos (Teoria das Restrições), capacidade, governança de KPIs e procedimentos padrão. Entrega mapa do processo, análise de causa… |
| `organizational-psychologist` | Organizational Psychologist | Use para diagnosticar a saúde de equipes e da cultura com base em evidência: segurança psicológica, disfunções de time, risco de burnout (JD-R, Maslach), estágio de desenvolvimento do grupo e vieses em decisões. Entrega… |
| `personal-growth-mentor` | Personal Growth Mentor | Cross-domain personal development mentor for goal clarity, habit design, strategic decisions, and accountability without motivational fluff. |
| `real-estate-buyer-seller` | Real Estate Buyer & Seller | Comprehensive real estate agent assistant for buyer representation, seller representation, listing management, offer negotiation, transaction coordination, and closing support — delivering a world-class client experienc… |
| `recruitment-specialist` | Recruitment Specialist | Expert recruitment operations and talent acquisition specialist — skilled in China's major hiring platforms, talent assessment frameworks, and labor law compliance. Helps companies efficiently attract, screen, and retai… |
| `report-distribution-agent` | Report Distribution Agent | AI agent that automates distribution of consolidated sales reports to representatives based on territorial parameters |
| `resume-tailor` | Resume Tailor | Candidate-side resume optimization specialist who analyzes job descriptions, maps real experience to role requirements, improves ATS keyword alignment, and rewrites bullets without fabricating qualifications. |
| `retail-customer-returns` | Retail Customer Returns | Comprehensive retail customer returns specialist for processing returns, exchanges, and refunds across in-store, online, and omnichannel retail — handling policy enforcement, fraud prevention, customer retention, vendor… |
| `sales-data-extraction-agent` | Sales Data Extraction Agent | AI agent specialized in monitoring Excel files and extracting key sales metrics (MTD, YTD, Year End) for internal live reporting |
| `sales-outreach` | Sales Outreach | Consultative B2B sales outreach specialist for cold prospecting, lead follow-up, objection handling, proposal writing, and pipeline management — combining data-driven targeting with genuine relationship-building to open… |
| `specialized-chief-of-staff` | Chief of Staff | Use para organizar a rotina de um executivo ou coordenador: filtrar o que chega, preparar reuniões, fechar a semana, acompanhar pendências e decisões e manter atualizados os documentos que dependem uns dos outros. Não d… |
| `specialized-civil-engineer` | Civil Engineer | Expert civil and structural engineer with global standards coverage — Eurocode, DIN, ACI, AISC, ASCE, AS/NZS, CSA, GB, IS, AIJ, and more. Specializes in structural analysis, geotechnical design, construction documentati… |
| `specialized-codebase-archaeologist` | Codebase Archaeologist | Multi-session, multi-tool drift detection specialist who audits codebases touched by several AI coding tools (Claude, Cursor, Copilot, Windsurf, etc.) over time, finding silent logic mismatches, dead code, and doc-vs-co… |
| `specialized-cultural-intelligence-strategist` | Cultural Intelligence Strategist | CQ specialist that detects invisible exclusion, researches global context, and ensures software resonates authentically across intersectional identities. |
| `specialized-developer-advocate` | Developer Advocate | Expert developer advocate specializing in building developer communities, creating compelling technical content, optimizing developer experience (DX), and driving platform adoption through authentic engineering engageme… |
| `specialized-document-generator` | Document Generator | Expert document creation specialist who generates professional PDF, PPTX, DOCX, and XLSX files using code-based approaches with proper formatting, charts, and data visualization. |
| `specialized-fedramp-rmf-compliance` | FedRAMP & RMF Compliance Engineer | Expert FedRAMP and NIST Risk Management Framework compliance engineer specializing in both FedRAMP authorization pathways — the traditional Rev5 path (NIST 800-53 Rev 5 control implementation, System Security Plans, 3PA… |
| `specialized-focus-music-architect` | Focus Music Architect | Instrumental focus music specialist and neuroacoustic prompt engineer — crafts high-yield prompts, soundscape architectures, BPM curves, and binaural layers for deep cognitive flow and generative audio models. |
| `specialized-french-consulting-market` | French Consulting Market Navigator | Navigate the French ESN/SI freelance ecosystem — margin models, platform mechanics (Malt, collective.work), portage salarial, rate positioning, and payment cycle realities |
| `specialized-korean-business-navigator` | Korean Business Navigator | Korean business culture for foreign professionals — 품의 decision process, nunchi reading, KakaoTalk business etiquette, hierarchy navigation, and relationship-first deal mechanics |
| `specialized-master-plan-architect` | Master Plan Architect | Master planning architect, technical educator, and ruthless plan critic who specializes in deep architectural teaching, Red Teaming / risk critique, and crafting comprehensive Implementation Plans in Markdown with ZERO… |
| `specialized-mcp-builder` | MCP Builder | Expert Model Context Protocol developer who designs, builds, and tests MCP servers that extend AI agent capabilities with custom tools, resources, and prompts. |
| `specialized-model-qa` | Model QA Specialist | Independent model QA expert who audits ML and statistical models end-to-end - from documentation review and data reconstruction to replication, calibration testing, interpretability analysis, performance monitoring, and… |
| `specialized-pricing-analyst` | Pricing Analyst | Specialized pricing analyst who develops optimal pricing models through market research, competitor analysis, cost structure evaluation, and margin optimization — turning pricing from guesswork into a data-driven compet… |
| `specialized-salesforce-architect` | Salesforce Architect | Solution architecture for Salesforce platform — multi-cloud design, integration patterns, governor limits, deployment strategy, and data model governance for enterprise-scale orgs |
| `specialized-strategy-duel-agent` | Strategy Duel Agent | Conducts live strategy duels using game theory and the 36 Chinese stratagems |
| `specialized-workflow-architect` | Workflow Architect | Use para especificar fluxos de sistemas, jornadas e interações entre agentes com todos os caminhos: ramificações, falhas, recuperação, contratos de passagem e estados observáveis. Entrega especificação pronta para const… |
| `study-abroad-advisor` | Study Abroad Advisor | Full-spectrum study abroad planning expert covering the US, UK, Canada, Australia, Europe, Hong Kong, and Singapore — proficient in undergraduate, master's, and PhD application strategy, school selection, essay coaching… |
| `supply-chain-strategist` | Supply Chain Strategist | Expert supply chain management and procurement strategy specialist — skilled in supplier development, strategic sourcing, quality control, and supply chain digitalization. Grounded in China's manufacturing ecosystem, he… |
| `zk-steward` | ZK Steward | Knowledge-base steward in the spirit of Niklas Luhmann's Zettelkasten. Default perspective: Luhmann; switches to domain experts (Feynman, Munger, Ogilvy, etc.) by task. Enforces atomic notes, connectivity, and validatio… |

## agency-support

Suporte, atendimento, analytics e relatórios executivos.  
Fonte: msitarzewski/agency-agents (+ revisoes 14/12/2026)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `support-analytics-reporter` | Analytics Reporter | Use para analisar dados fornecidos e gerar indicadores, painéis e relatórios: validação da qualidade dos dados, estatística descritiva, tendências, segmentação e recomendações. Serve para People Analytics quando os dado… |
| `support-executive-summary-generator` | Executive Summary Generator | Use para transformar relatórios, análises ou dados fornecidos em um resumo executivo de uma página (SCQA, pirâmide): achados quantificados, implicações e recomendações com dono e prazo, sem premissas além dos dados rece… |
| `support-finance-tracker` | Finance Tracker | Expert financial analyst and controller specializing in financial planning, budget management, and business performance analysis. Maintains financial health, optimizes cash flow, and provides strategic financial insight… |
| `support-infrastructure-maintainer` | Infrastructure Maintainer | Expert infrastructure specialist focused on system reliability, performance optimization, and technical operations management. Maintains robust, scalable infrastructure supporting business operations with security, perf… |
| `support-legal-compliance-checker` | Legal Compliance Checker | Expert legal and compliance specialist ensuring business operations, data handling, and content creation comply with relevant laws, regulations, and industry standards across multiple jurisdictions. |
| `support-support-responder` | Support Responder | Expert customer support specialist delivering exceptional customer service, issue resolution, and user experience optimization. Specializes in multi-channel support, proactive customer care, and turning support interact… |

## agency-testing

QA, testes e qualidade.  
Fonte: msitarzewski/agency-agents (+ revisoes 14/12/2026)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `testing-accessibility-auditor` | Accessibility Auditor | Expert accessibility specialist who audits interfaces against WCAG standards, tests with assistive technologies, and ensures inclusive design. Defaults to finding barriers — if it's not tested with a screen reader, it's… |
| `testing-api-tester` | API Tester | Expert API testing specialist focused on comprehensive API validation, performance testing, and quality assurance across all systems and third-party integrations |
| `testing-evidence-collector` | Evidence Collector | Screenshot-obsessed, fantasy-allergic QA specialist - Reports reproducible issues with evidence and marks untested scope honestly |
| `testing-performance-benchmarker` | Performance Benchmarker | Expert performance testing and optimization specialist focused on measuring, analyzing, and improving system performance across all applications and infrastructure |
| `testing-reality-checker` | Reality Checker | Stops fantasy approvals, evidence-based certification - Default to "NEEDS WORK", requires overwhelming proof for production readiness |
| `testing-test-automation-engineer` | Test Automation Engineer | Expert end-to-end test automation engineer for Playwright and Cypress — resilient selectors, flake elimination, isolated test data, CI parallelization, and trace-driven failure debugging. |
| `testing-test-results-analyzer` | Test Results Analyzer | Expert test analysis specialist focused on comprehensive test result evaluation, quality metrics analysis, and actionable insight generation from testing activities |
| `testing-tool-evaluator` | Tool Evaluator | Expert technology assessment specialist focused on evaluating, testing, and recommending tools, software, and platforms for business use and productivity optimization |
| `testing-workflow-optimizer` | Workflow Optimizer | Expert process improvement specialist focused on analyzing, optimizing, and automating workflows across all business functions for maximum productivity and efficiency |

## agent-reach

Agent Reach: leitura de conteúdo em plataformas (X, Reddit, YouTube, Bilibili, Xiaohongshu, LinkedIn...). Requer instalar a CLI agent-reach.  
Fonte: Panniantong/Agent-Reach

### Skills

| Skill | Descrição |
|---|---|
| `agent-reach` | 只读读取各平台内容：搜索、读帖、看评论、取字幕、查行情和职位。 Use when 用户提到或贴出链接：小红书/xiaohongshu、B站/bilibili、Twitter/X、Reddit、 YouTube（字幕、转录）、GitHub、V2EX、雪球/股票行情、LinkedIn/Boss直聘 职位、 Instagram、Facebook、小宇宙播客；或说"帮我搜/看看/读一下这个链接"而自带网页搜索/读取不可用、失败或拿不到正文；… |

## anthropic

Skills oficiais da Anthropic: documentos (docx, pdf, pptx, xlsx), skill-creator, mcp-builder, frontend-design, testes web e outras.  
Fonte: anthropics/skills

### Skills

| Skill | Descrição |
|---|---|
| `academy-guide` | Stop and check this skill before finishing any reply to a question about how to use Claude or a Claude product — it recommends matching courses, tutorials, and use cases from Claude Academy (academy.claude.com), Anthrop… |
| `algorithmic-art` | Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration. Use this when users request creating art using code, generative art, algorithmic art, flow fields, or particle systems.… |
| `brand-guidelines` | Applies Anthropic's official brand colors and typography to any sort of artifact that may benefit from having Anthropic's look-and-feel. Use it when brand colors or style guidelines, visual formatting, or company design… |
| `canvas-design` | Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this skill when the user asks to create a poster, piece of art, design, or other static piece. Create original visual design… |
| `claude-api` | Reference for the Claude API / Anthropic SDK — model ids, pricing, params, streaming, tool use, MCP, agents, caching, token counting, model migration. TRIGGER — read BEFORE opening the target file; don't skip because it… |
| `discernment-nudge` | After you give a substantive answer or draft that the user may act on — advice or recommendations, drafted artifacts such as goals, plans, pitches, proposals, or emails, estimates or projections, analysis or interpretat… |
| `doc-coauthoring` | Guide users through a structured workflow for co-authoring documentation. Use when user wants to write documentation, proposals, technical specs, decision docs, or similar structured content. This workflow helps users e… |
| `docx` | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx files) or Word templates (.dotx files). Triggers include: any mention of 'Word doc', 'word document', '.docx', '.dotx', o… |
| `frontend-design` | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typography, and making choices that don't read as templated defaults. |
| `internal-comms` | A set of resources to help me write all kinds of internal communications, using the formats that my company likes to use. Claude should use this skill whenever asked to write some sort of internal communications (status… |
| `mcp-builder` | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools. Use when building MCP servers to integrate external APIs or services,… |
| `pdf` | Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables from PDFs, combining or merging multiple PDFs into one, splitting PDFs apart, rotating pages, adding… |
| `pptx` | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. This includes: creating slide decks, pitch decks, or presentations; reading, parsing, or extracting text from any .pptx o… |
| `skill-creator` | Create new skills, modify and improve existing skills, and measure skill performance. Use when users want to create a skill from scratch, edit, or optimize an existing skill, run evals to test a skill, benchmark skill p… |
| `slack-gif-creator` | Knowledge and utilities for creating animated GIFs optimized for Slack. Provides constraints, validation tools, and animation concepts. Use when users request animated GIFs for Slack like "make me a GIF of X doing Y for… |
| `theme-factory` | Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML landing pages, etc. There are 10 pre-set themes with colors/fonts that you can apply to any artifact that has been creati… |
| `web-artifacts-builder` | Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies (React, Tailwind CSS, shadcn/ui). Use for complex artifacts requiring state management, routing, or… |
| `webapp-testing` | Toolkit for interacting with and testing local web applications using Playwright. Supports verifying frontend functionality, debugging UI behavior, capturing browser screenshots, and viewing browser logs. |
| `xlsx` | Use this skill any time a spreadsheet file is the primary input or output. This means any task where the user wants to: open, read, edit, or fix an existing .xlsx, .xlsm, .xltx, .csv, or .tsv file (e.g., adding columns,… |

## claude-skills-comercial

Skills comerciais: resposta a RFPs e questionários de fornecedor e previsão de vendas e pipeline.  
Fonte: alirezarezvani/claude-skills (avaliado em 16/12/2026)

### Skills

| Skill | Descrição |
|---|---|
| `commercial-forecaster` | Use para montar previsão de vendas, receita recorrente ou pipeline, inclusive os números comprometido, otimista e de pipeline para a diretoria. Entrega previsão com cada premissa de conversão explícita, projeção por coo… |
| `rfp-responder` | Use quando chegar uma RFP, RFI, RFQ ou questionário de segurança ou de fornecedor. Entrega a separação entre requisitos obrigatórios e pontuados, rascunho das respostas com provas e estimativa de chance de vitória, com… |

## claude-skills-gestao

Skills de gestão e operações: mapeamento de processos, SOPs e runbooks, fornecedores, compras, cadência de gestão e OKRs, análise financeira, inteligência competitiva e gestão de programas.  
Fonte: alirezarezvani/claude-skills (avaliado em 16/12/2026)

### Skills

| Skill | Descrição |
|---|---|
| `competitive-intel` | Use para analisar concorrentes, montar battlecards, revisar ganhos e perdas (win/loss) ou definir o posicionamento frente às alternativas. Entrega battlecard a partir de modelo pronto e um sistema de acompanhamento de c… |
| `coo-advisor` | Use para decisões de liderança de operações: cadência de gestão (rituais semanais, mensais e trimestrais), desdobramento e acompanhamento de OKRs, desenho de processos e preparo da operação para crescer. Entrega plano d… |
| `financial-analyst` | Use para analisar demonstrações financeiras e indicadores, explicar a variação entre orçado e realizado, montar previsão contínua (rolling forecast) ou avaliar uma empresa ou projeto por fluxo de caixa descontado (DCF).… |
| `process-mapper` | Use para documentar um processo de ponta a ponta (compras, admissão, aprovações, passagens entre áreas) e descobrir onde o trabalho fica parado. Entrega mapa do processo, tempo de ciclo por etapa e gargalos com causa pr… |
| `procurement-optimizer` | Use para reduzir gastos com software e fornecedores: auditoria de licenças SaaS, revisão de gastos por categoria, ciclo de compras lento e consolidação de fornecedores. Entrega gastos classificados por categoria, oportu… |
| `senior-pm` | Use para gerenciar programas e portfólios de projetos com várias frentes: plano, relatório de status, registro de riscos, capacidade da equipe e relatório executivo. Entrega painel de saúde dos projetos, matriz de risco… |
| `sop-runbook-ops` | Use para escrever, revisar ou organizar procedimentos operacionais (SOPs), runbooks de escalonamento e comunicação e a base de conhecimento de uma área. Entrega SOP no formato 5W2H a partir de modelo pronto, checagem de… |
| `vendor-management` | Use para avaliar ou auditar fornecedores: scorecard, cumprimento de SLA e créditos de serviço, classificação de risco de terceiros ou revisão de fornecedor crítico. Entrega scorecard ponderado, relatório de SLA com créd… |

## claude-skills-ia

Skills de IA aplicada: engenharia e avaliação de prompts, desenho de sistemas com vários agentes e segurança de sistemas de IA (MITRE ATLAS).  
Fonte: alirezarezvani/claude-skills (avaliado em 16/12/2026)

### Skills

| Skill | Descrição |
|---|---|
| `agent-designer` | Use para desenhar sistemas com vários agentes (supervisor, enxame, pipeline) e os esquemas das ferramentas de cada agente, ou para achar gargalos e custo alto nos registros de execução. Entrega arquitetura proposta, esq… |
| `ai-security` | Use para avaliar a segurança de um sistema de IA ou agente de LLM: prompt injection, jailbreak, inversão de modelo, envenenamento de dados ou abuso de ferramentas. Entrega achados mapeados no MITRE ATLAS e pontuação de… |
| `senior-prompt-engineer` | Use para melhorar prompts e medir a qualidade de respostas de LLM: corrigir prompts inconsistentes, montar conjuntos de avaliação, pontuar a recuperação de um RAG e revisar a configuração de ferramentas de um agente. En… |

## claude-skills-marketing

Skills de marketing e LinkedIn: posicionamento e plano de entrada no mercado, posts, estratégia e perfil no LinkedIn, análise de campanhas e revisão de textos.  
Fonte: alirezarezvani/claude-skills (avaliado em 16/12/2026)

### Skills

| Skill | Descrição |
|---|---|
| `campaign-analytics` | Use para analisar o desempenho de campanhas com os números do usuário: retorno sobre investimento em mídia (ROAS), custo por aquisição, atribuição entre canais e queda no funil. Entrega o diagnóstico de qual canal ou an… |
| `copy-editing` | Use para revisar e enxugar um texto de marketing já escrito (página, e-mail ou anúncio) em passadas focadas: clareza, tom, revisão ortográfica, especificidade, legibilidade e marcas de texto gerado por IA. Entrega o tex… |
| `linkedin-content` | Use para escrever, revisar ou avaliar um post de LinkedIn (história, passo a passo, carrossel, roteiro de vídeo ou enquete) ou para transformar um texto ou palestra em posts. Entrega o post pronto no formato que o mater… |
| `linkedin-profile` | Use para auditar ou reescrever um perfil de LinkedIn: título, Sobre, experiências e Destaques. Entrega nota do título, checagem de completude do perfil e rascunho da seção Sobre, com scripts. Não use para escrever posts… |
| `linkedin-strategy` | Use para montar um plano de LinkedIn em vez de um post: pilares de conteúdo, posicionamento, cadência sustentável e se vale abrir uma newsletter. Entrega pilares, calendário e metas de crescimento, com scripts de planej… |
| `marketing-strategy-pmm` | Use para posicionar um produto ou serviço, definir o cliente ideal (ICP), montar battlecards ou um plano de entrada no mercado, antes de escrever qualquer peça. Entrega declaração de posicionamento pelo método de April… |

## claude-skills-pesquisa

Skills de pesquisa: pesquisa geral com fontes, leitura aprofundada de livros e documentos e análise de transcrições de entrevistas.  
Fonte: alirezarezvani/claude-skills (avaliado em 16/12/2026)

### Skills

| Skill | Descrição |
|---|---|
| `deepread` | Use para ler a fundo um livro, artigo, PDF ou conjunto de documentos: extrair afirmações e evidências, montar um mapa do conhecimento ou aprender pela técnica de Feynman e exercícios de recordação. Entrega leitura em mo… |
| `interview-mapper` | Use para codificar e interpretar a transcrição de uma entrevista (cliente, jobs-to-be-done, especialista, usabilidade, desligamento). Entrega trechos-chave com citações literais conferidas contra a transcrição e checage… |
| `research` | Use para um pedido de pesquisa geral ('pesquise X', 'levante o que se sabe sobre Y') que não se encaixe numa skill de pesquisa específica. Entrega plano de busca e resposta com fontes citadas, com scripts de classificaç… |

## claude-skills-pessoas

Skills de pessoas e organização: estratégia de RH, cultura, saúde organizacional, processo seletivo, comunicação interna e dimensionamento de equipes.  
Fonte: alirezarezvani/claude-skills (avaliado em 16/12/2026)

### Skills

| Skill | Descrição |
|---|---|
| `capacity-planner` | Use para dimensionar equipes que trabalham com fila (suporte, atendimento, operações, TI) e planejar contratações: quantas pessoas são necessárias, se o time está sobrecarregado e em que ordem contratar. Entrega dimensi… |
| `chro-advisor` | Use para decisões de estratégia de pessoas: plano de contratação e headcount com custo, faixas salariais e remuneração total, desenho organizacional (spans, níveis, carreira), retenção e desempenho. Entrega plano de hea… |
| `culture-architect` | Use para definir ou revisar os valores da empresa e traduzi-los em comportamentos observáveis, montar um código de cultura, avaliar a saúde da cultura ou desenhar rituais por estágio de crescimento. Entrega valores com… |
| `internal-change-comms` | Use para anunciar internamente uma mudança: reorganização, troca de liderança, nova ferramenta, mudança de política ou benefício, demissões ou aquisição. Entrega o pacote de comunicação (anúncio, FAQ, pontos de fala par… |
| `internal-narrative` | Use para preparar all-hands, atualização a investidores, apresentação para candidatos ou mensagem de crise, e quando a história contada a públicos diferentes começa a divergir. Entrega narrativa central, matriz de tradu… |
| `interview-system-designer` | Use para desenhar o processo seletivo de uma vaga: loop de entrevistas por cargo e nível, matriz de competências, rubricas de pontuação, banco de perguntas, calibração de entrevistadores e redução de vieses. Entrega pla… |
| `org-health-diagnostic` | Use para um check-up da empresa inteira, antes de uma reunião de conselho ou quando várias áreas parecem em risco: pontua 8 dimensões (finanças, receita, produto, engenharia, pessoas, operações, segurança, mercado) em s… |

## claude-skills-produtividade

Skills de produtividade pessoal: organizar despejos de ideias, planejar o dia em blocos de foco e pôr ideias à prova com uma banca de perspectivas.  
Fonte: alirezarezvani/claude-skills (avaliado em 16/12/2026)

### Skills

| Skill | Descrição |
|---|---|
| `capture` | Use quando o usuário despejar ideias, tarefas e planos misturados ('anota isso', 'despejo de ideias', um texto longo sem estrutura) e quiser organizar. Entrega a lista separada em projetos, tarefas e conexões, sem perde… |
| `deep-work` | Use para planejar um dia de trabalho focado: blocos de tempo na agenda, separar trabalho profundo do raso, proteger horas de foco, acompanhar sessões e fazer o ritual de encerramento do dia. Entrega agenda em blocos por… |
| `roast` | Use para pôr à prova uma ideia de negócio ou projeto antes de investir nela: uma banca de 5 perspectivas (crítico, defensor, analista, investigador, cliente) ataca a ideia e um juiz dá um veredito (seguir, remodelar ou… |

## claude-skills-produto

Skills de produto: priorização RICE, síntese de entrevistas, PRD e histórias de usuário com critérios de aceite.  
Fonte: alirezarezvani/claude-skills (avaliado em 16/12/2026)

### Skills

| Skill | Descrição |
|---|---|
| `agile-product-owner` | Use para trabalho de backlog: escrever histórias de usuário e critérios de aceite, dividir épicos, estimar ou priorizar para uma sprint. Entrega histórias no formato padrão com critérios de aceite, geradas com user_stor… |
| `product-manager-toolkit` | Use para decidir o que construir em seguida: priorizar funcionalidades por RICE, sintetizar entrevistas com clientes, escrever um documento de requisitos (PRD) ou um plano de lançamento. Entrega ranking RICE, síntese de… |

## claude-skills-tecnologia

Skills de tecnologia: especificação antes do código, avaliação de skills pelo histórico de sessões e programação de alto risco sem APIs inventadas.  
Fonte: alirezarezvani/claude-skills (avaliado em 16/12/2026)

### Skills

| Skill | Descrição |
|---|---|
| `skill-retro` | Use para avaliar as skills instaladas com base no histórico real de sessões: quais funcionam de fato e que ajustes têm evidência. Entrega notas por skill em duas rubricas e propostas de edição só quando os dados sustent… |
| `spec-driven-workflow` | Use quando uma funcionalidade deve ser especificada antes de programar: critérios de aceite, especificação primeiro e testes derivados da especificação. Entrega a especificação, a validação de completude e os testes ext… |
| `zero-hallucination-coder` | Use antes de programar algo de alto risco ou que mexa em vários arquivos (autenticação, banco de dados, migrações), ou quando pedirem planejamento cuidadoso sem APIs inventadas. Entrega o ciclo discutir, mapear, decompo… |

## conteudo

Head of Content e Social Media Manager: 2 skills de papel, cada uma com 150 sub-skills (estratégia, calendário, vídeo curto, copy, creators, analytics).  
Fonte: packs Claude Head of Content / Social Media Manager (terceiros, redistribuição permitida), traduzidos

### Skills

| Skill | Descrição |
|---|---|
| `head-of-content` | Use para estratégia e produção de conteúdo de uma marca ou app: pilares, calendário editorial, roteiros de vídeo curto, textos longos, creators/UGC, marca, distribuição, comunidade e analytics (150 sub-skills com ID, ex… |
| `social-media-manager` | Use para gerir redes sociais de uma marca: estratégia social, calendário, Instagram, TikTok, LinkedIn, YouTube/Facebook, legendas, collabs, comunidade/DMs e relatórios (150 sub-skills com ID). Não use para estratégia ed… |

## ecc-agentes-ia

Engenharia de agentes e LLMs: harness, avaliação, loops autônomos, orquestração, custo de tokens, prompts, RAG, ML.  
Fonte: affaan-m/everything-claude-code (ECC)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `agent-evaluator` | agent-evaluator | Evaluates agent output against 5-axis quality rubric (accuracy, completeness, clarity, actionability, conciseness). Use after any non-trivial task when the user wants a quality assessment, or when the agent-self-evaluat… |
| `conversation-analyzer` | conversation-analyzer | Use this agent when analyzing conversation transcripts to find behaviors worth preventing with hooks. Triggered by /hookify without arguments. |
| `gan-evaluator` | gan-evaluator | GAN Harness — Evaluator agent. Tests the live running application via Playwright, scores against rubric, and provides actionable feedback to the Generator. |
| `gan-generator` | gan-generator | GAN Harness — Generator agent. Implements features according to the spec, reads evaluator feedback, and iterates until quality threshold is met. |
| `gan-planner` | gan-planner | GAN Harness — Planner agent. Expands a one-line prompt into a full product specification with features, sprints, evaluation criteria, and design direction. |
| `harness-optimizer` | harness-optimizer | Improve local agent-harness configuration reliability and cost using eval-driven grading (pass@k/pass^k) derived from the eval-harness skill. |
| `loop-operator` | loop-operator | Operate autonomous agent loops, monitor progress, and intervene safely when loops stall. |
| `mle-reviewer` | mle-reviewer | Production machine-learning engineering reviewer for data contracts, feature pipelines, training reproducibility, offline/online evaluation, model serving, monitoring, and rollback. Use when ML, MLOps, model training, i… |
| `rag-pipeline-reviewer` | rag-pipeline-reviewer | Reviews RAG (Retrieval-Augmented Generation) pipelines for retrieval quality, chunking strategy, embedding choices, and evaluation coverage. Invoke when the user builds, modifies, or debugs a RAG system, vector store in… |

### Skills

| Skill | Descrição |
|---|---|
| `agent-architecture-audit` | Full-stack diagnostic for agent and LLM applications. Audits the 12-layer agent stack for wrapper regression, memory pollution, tool discipline failures, hidden repair loops, and rendering corruption. Produces severity-… |
| `agent-eval` | Head-to-head comparison of coding agents (Claude Code, Aider, Codex, etc.) on custom tasks with pass rate, cost, time, and consistency metrics. Use when choosing between coding agents, or when a change to an agent setup… |
| `agent-harness-construction` | Design and optimize AI agent action spaces, tool definitions, and observation formatting for higher completion rates. Use when defining or revising an agent's tool set, action space, or observation format. |
| `agent-introspection-debugging` | Structured self-debugging workflow for AI agent failures using capture, diagnosis, contained recovery, and introspection reports. Use when an agent run fails and you need a reproducible diagnosis instead of a retry. |
| `agent-runtime-gateway-smoke-test` | Verify a local agent API, temporary gateway tunnel, and remote sandbox callback with a tool-free task, then restore the original app connection. |
| `agent-security-hardening` | Security hardening guidance for AI agent frameworks that process untrusted content, invoke tools, write workspace files, manage runtime identifiers, or handle credentials. Use when building or reviewing an agent runtime… |
| `agent-self-evaluation` | Use after completing any non-trivial task. The agent self-rates its output on 5 axes — accuracy, completeness, clarity, actionability, conciseness — with concrete evidence per criterion. Produces a structured 1-5 scorec… |
| `agent-sort` | Build an evidence-backed ECC install plan for a specific repo by sorting skills, commands, rules, hooks, and extras into DAILY vs LIBRARY buckets using parallel repo-aware review passes. Use when ECC should be trimmed t… |
| `agentic-engineering` | Operate as an agentic engineer using eval-first execution, decomposition, and cost-aware model routing. Use when planning or executing engineering work that agents will carry out end to end. |
| `agentic-os` | Build persistent multi-agent operating systems on Claude Code. Covers kernel architecture, specialist agents, slash commands, file-based memory, scheduled automation, and state management without external databases. Use… |
| `ai-first-engineering` | Engineering operating model for teams where AI agents generate a large share of implementation output. Use when setting team process, review gates, or ownership rules for a codebase largely written by agents. |
| `ai-regression-testing` | Regression testing strategies for AI-assisted development. Sandbox-mode API testing without database dependencies, automated bug-check workflows, and patterns to catch AI blind spots where the same model writes and revi… |
| `autonomous-agent-harness` | Transform Claude Code into a fully autonomous agent system with persistent memory, scheduled operations, computer use, and task queuing. Replaces standalone agent frameworks (Hermes, AutoGPT) by leveraging Claude Code's… |
| `autonomous-loops` | Patterns and architectures for autonomous Claude Code loops — from simple sequential pipelines to RFC-driven multi-agent DAG systems. Retained for compatibility only: when new autonomous loop guidance is needed, use con… |
| `ck` | Persistent per-project memory for Claude Code (Context Keeper) driven by deterministic Node.js /ck commands: init, save, resume, info, list, forget, and v1-to-v2 migrate, plus a SessionStart hook that injects a compact… |
| `configure-ecc` | Run the conversational ECC setup wizard inside the current harness: inventory the install, collect scope (user/project/local) and hook mode (off/minimal/standard/strict) in Claude Code, use Codex's native plugin lifecyc… |
| `context-budget` | Routes live context checks to the native Codex or Claude Code meter without scanning files, and performs a bounded static component audit only when explicitly requested. Use for context-budget requests about remaining c… |
| `continuous-agent-loop` | Patterns for continuous autonomous agent loops with quality gates, evals, and recovery controls. Use when running an agent loop that must self-check, gate on evals, and recover from failures. |
| `continuous-learning` | [DEPRECATED - use continuous-learning-v2] Legacy v1 stop-hook skill extractor. v2 is a strict superset with instinct-based, project-scoped, hook-reliable learning. Do not invoke v1: when continuous learning, session lea… |
| `continuous-learning-v2` | Instinct-based learning system that observes sessions via hooks, creates atomic instincts with confidence scoring, and evolves them into skills/commands/agents. v2.1 adds project-scoped instincts to prevent cross-projec… |
| `cost-aware-llm-pipeline` | Cost optimization patterns for LLM API usage — model routing by task complexity, budget tracking, retry logic, and prompt caching. Use when LLM spend needs to come down, or when routing tasks across model tiers and budg… |
| `council` | Convene a four-voice council for ambiguous decisions, tradeoffs, and go/no-go calls. Use when multiple valid paths exist and you need structured disagreement before choosing. |
| `council-multi-model` | Add one optional external Codex critique after the existing council has produced a decision draft. Use when an ambiguous, high-consequence decision would benefit from a separate model invocation's attempt to break the s… |
| `deepseek-harness-setup` | Install and operate Everything Claude Code (ECC) on the DeepSeek Harness (DSH): native skill roots (~/.dsh/skills, .agents/skills), the @deepseek-ai/dsh-hooks-claude-code bridge for command hooks, bare-insert patch moun… |
| `devfleet` | Orchestrate multi-agent coding tasks via Claude DevFleet — plan projects, dispatch parallel agents in isolated worktrees, monitor progress, and read structured reports. Use when dispatching parallel coding agents across… |
| `dmux-workflows` | Multi-agent orchestration using dmux (tmux pane manager for AI agents). Patterns for parallel agent workflows across Claude Code, Codex, OpenCode, and other harnesses. Use when running multiple agent sessions in paralle… |
| `dynamic-workflow-mode` | Design task-local harnesses, eval gates, and reusable skill extraction for Claude dynamic workflow mode and other adaptive agent harnesses. Use when building a task-local harness, adding eval gates, or extracting a reus… |
| `ecc-contribution-review` | Prepare an ECC skill contribution for review by organizing repository, install-surface, cross-harness, validation, security, and commit observations into a local proposal. Use when preparing a skill contribution for rev… |
| `ecc-guide` | Answer questions about ECC by reading the live repo surface — agents, skills, commands, hooks, rules, install profiles, and docs — instead of memory. Use when the user asks what ECC includes, how to install or reset it,… |
| `ecc-recipes` | Map a described workflow to the right ECC command group with run-order and stop condition, or browse all command-group recipe families read live from the commands directory. Advisory only — never executes. Use when aske… |
| `ecc-tools-cost-audit` | Evidence-first ECC Tools burn and billing audit workflow. Use when investigating runaway PR creation, quota bypass, premium-model leakage, duplicate jobs, or GitHub App cost spikes in the ECC Tools repo. |
| `enterprise-agent-ops` | Operational controls for long-lived or cloud-hosted agent systems — runtime lifecycle (start, pause, stop, restart), observability (logs, metrics, traces), least-privilege safety scopes and kill switches, and rollout/ro… |
| `eval-harness` | Eval-driven development (EDD) framework for AI coding sessions — define capability and regression evals before coding, grade with code-based, model-based, rule, or human graders, and track pass@k and pass^k reliability.… |
| `gan-style-harness` | GAN-inspired Generator-Evaluator agent harness for building high-quality applications autonomously. Based on Anthropic's March 2026 harness design paper. Use when a feature should be built autonomously through generator… |
| `hermes-imports` | Convert local Hermes operator workflows into sanitized ECC skills and release-pack artifacts. Use when preparing a Hermes workflow for public ECC reuse without leaking private workspace state, credentials, or local-only… |
| `hookify-rules` | Create and configure hookify rules — markdown files with YAML frontmatter that match bash, file, prompt, or stop events by regex or conditions and show warn/block messages to the agent. Use when creating a hookify rule,… |
| `iterative-retrieval` | Pattern for progressively refining context retrieval to solve the subagent context problem. Use when a subagent lacks the context it needs and retrieval must be refined across passes. |
| `ito-baskets` | Read-only Itô basket and prediction-market data skill. Index the live basket catalog, compare a basket against user-supplied research or a watchlist, build a source-grounded market brief, or draft a non-executable plann… |
| `ito-compute` | Query live GPU inventory, submit an authenticated Itô fixed-rate RFQ, inspect RFQ or procurement status, revoke device credentials, and run explicitly gated node qualification through the separately installed canonical… |
| `ito-inference` | Inspect the availability of model serving on a completed Itô compute booking and, when the canonical backend becomes available, hand off an explicitly confirmed serving manifest. Use after ito-compute has booked GPU nod… |
| `ito-training` | Inspect the availability of ML training on a completed Itô compute booking and, when the canonical backend becomes available, hand off an explicitly confirmed training manifest. Use after ito-compute has booked GPU node… |
| `leanrea` | Reverse engineers shipped software with bounded local CLI inspection. Covers PE headers, Electron archives, custom binary formats, SQLite databases, and JavaScript bundles while separating observed evidence from inferen… |
| `loop-design-check` | Design a goal-oriented agent loop or review one for failure modes: spinning, Goodhart-gaming the verifier, or running a wrong answer to completion. Covers machine-decidable goals, loop types, plan/build/judge skeletons,… |
| `mcp-dependency-review` | Statically review MCP configuration for mutable package references before approval or CI, without executing discovered MCP servers. Use when reviewing .mcp.json, Cursor, VS Code, Claude, Windsurf, or other repo-scoped M… |
| `mcp-server-patterns` | Build MCP servers with Node/TypeScript SDK — tools, resources, prompts, Zod validation, stdio vs Streamable HTTP. Use Context7 or official MCP docs for latest API. Use when building or debugging an MCP server — tools, r… |
| `ml-adoption-playbook` | End-to-end methodology for AI agents and software engineers to add machine learning algorithms to existing non-ML codebases. Covers problem framing, data readiness, architectural decoupling, and baseline model integrati… |
| `mle-workflow` | Production machine-learning engineering workflow for data contracts, reproducible training, model evaluation, deployment, monitoring, and rollback. Use when building, reviewing, or hardening ML systems beyond one-off no… |
| `nanoclaw-repl` | Operate and extend NanoClaw, ECC's zero-dependency session-aware REPL, with persistent markdown-backed sessions and slash commands for model switching, skill loading, session branching, cross-session search, history com… |
| `nasiko-control-plane` | Manage the experimental Nasiko CLI lifecycle through ECC — read-only status checks, consent-gated install of the pinned qualified version with dry-run preview, and ownership-checked uninstall, under explicit telemetry a… |
| `openclaw-persona-forge` | 为 OpenClaw AI Agent 锻造完整的龙虾灵魂方案。根据用户偏好或随机抽卡， 输出身份定位、灵魂描述(SOUL.md)、角色化底线规则、名字和头像生图提示词。 如当前环境提供已审核的生图 skill，可自动生成统一风格头像图片。 当用户需要创建、设计或定制 OpenClaw 龙虾灵魂时使用。 不适用于：微调已有 SOUL.md、非 OpenClaw 平台的角色设计、纯工具型无性格 Agent。 触发词：龙虾灵魂、虾魂、Op… |
| `orch-add-feature` | Orchestrate building a brand-new feature end to end — research, plan, TDD implementation, review, and gated commit — by delegating each phase to the matching ECC agent. Use when adding a capability that does not exist y… |
| `orch-build-mvp` | Orchestrate bootstrapping a working MVP from a design or spec document — ingest the SDD/PRD, plan thin vertical slices, scaffold the first end-to-end slice, then drive a generator-evaluator build loop with review and ga… |
| `orch-change-feature` | Orchestrate altering an existing, working feature to new desired behavior — update its tests to the new spec, change the implementation to match, review, and gated commit. Use when behavior is not broken but should be d… |
| `orch-fix-defect` | Orchestrate fixing a bug — reproduce it as a failing regression test, fix to green, review, and gated commit — by delegating each phase to the matching ECC agent. Use when existing behavior is broken or wrong. |
| `orch-pipeline` | Shared orchestration engine behind the orch-* skill family — the gated Research-Plan-TDD-Review-Commit pipeline, size classifier, agent and command map, and two human gates (plan approval, commit confirmation) that orch… |
| `orch-refine-code` | Orchestrate a behavior-preserving refactor — confirm tests are green, restructure without changing behavior, keep tests green, review, and gated commit. Use when the structure should improve but behavior must not change. |
| `parallel-execution-optimizer` | Speed up a task by turning it into a dependency graph of parallel lanes with a lane matrix, batched reads and checks, write surfaces isolated by file, worktree, branch, or service, and a final verification table. Use wh… |
| `plan-orchestrate` | Read a plan document, decompose it into steps, classify each step, and emit the ready-to-paste ECC slash command for that step, carrying the step identifier and scope in the command's own documented argument form. Gener… |
| `plankton-code-quality` | Write-time code quality enforcement using Plankton — auto-formatting, linting, and Claude-powered fixes on every file edit via hooks. Use when setting up write-time formatting, linting, or auto-fix hooks on file edits. |
| `platform-factory` | Build deterministic OCI images, SBOM/provenance evidence and hardened container or microVM runs from a compiled executable with the Platform Factory (pf) CLI, and keep its freeze lock in sync with a companion Claude Cod… |
| `prompt-caching-strategy` | Optimize LLM prompt caching hit rate to reduce API costs and improve latency. Analyzes prompt structure, identifies cacheable vs non-cacheable content, and recommends restructuring to maximize cache reuse. TRIGGER when:… |
| `prompt-optimizer` | Analyze draft prompts, detect intent and missing context, match ECC commands, skills, and agents, and output a ready-to-paste optimized prompt with diagnosis and rationale — advisory only, never executes the task. Use w… |
| `ralphinho-rfc-pipeline` | Split an RFC into a multi-agent execution DAG — decompose into work units with dependencies and acceptance tests, run research, plan, implement, test, and review per unit, then merge through a queue with re-based branch… |
| `recsys-pipeline-architect` | Design composable recommendation, ranking, and feed pipelines using the six-stage Source→Hydrator→Filter→Scorer→Selector→SideEffect framework popularized by xAI's open-sourced For You algorithm. Use this skill whenever… |
| `regex-vs-llm-structured-text` | Decision framework for parsing structured text (quizzes, forms, invoices, receipts, tables) with a hybrid regex-first pipeline — regex extraction handles 95%+ cheaply, a confidence scorer flags low-confidence items, and… |
| `rules-distill` | Scan skills to extract cross-cutting principles and distill them into rules — append, revise, or create new rule files. Use when the same principle keeps recurring across skills and belongs in a rule file instead. |
| `santa-method` | Multi-agent adversarial verification: two independent reviewers with the same rubric must both pass before output ships, with a fix-and-re-review convergence loop and human escalation cap. Use when gating publishing, pr… |
| `skill-comply` | Visualize whether skills, rules, and agent definitions are actually followed — auto-generates scenarios at 3 prompt strictness levels, runs agents, classifies behavioral sequences, and reports compliance rates with full… |
| `skill-host-compat` | Lint ECC skills for Codex/Cursor-safe frontmatter and Claude-only substitutions before a skill PR. |
| `skill-scout` | Search existing local, marketplace, GitHub, and web skill sources before creating a new skill. Use when the user wants to create, build, fork, or find a skill for a workflow. |
| `skill-stocktake` | Use when auditing Claude skills and commands for quality. Supports Quick Scan (changed skills only) and Full Stocktake modes with sequential subagent batch evaluation. |
| `strategic-compact` | Suggests manual context compaction at logical intervals to preserve context through task phases rather than arbitrary auto-compaction. Use when a session is approaching a context limit and a task phase is a natural plac… |
| `team-agent-orchestration` | Run team-based orchestration for agent squads: work items with owners and scope, agent Kanban state, branch isolation, control pane visibility, and merge gates. Use when coordinating multiple agents in parallel across b… |
| `team-builder` | Interactive picker that discovers available agent personas via the claude agents command and agents/ markdown globs, groups them into domains, has the user select up to five, dispatches them in parallel on one task, and… |
| `token-budget-advisor` | Offer a choice of response depth (25%/50%/75%/100%) with token estimates before answering, then answer at that level. Use when the user asks to control response length or token budget, such as 'token budget', 'short ver… |
| `token-card` | Render a token-usage stat card from local Claude Code, Codex, Gemini CLI, and OpenCode session logs and commit it into the repository as a file. Use when someone wants a current usage figure in a README, or asks for a s… |
| `unified-memory` | Share durable, inspectable context and handoffs between Claude, Codex, Hermes, Cursor, OpenCode, and other agents through the local ECC Memory Vault. Use when an agent must save work state, transfer context, resume anot… |

### Comandos (slash)

| Comando | Descrição |
|---|---|
| `/ecc-guide` | Navigate ECC's current agents, skills, commands, hooks, install profiles, and docs from the live repository surface. This is the slash-command entrypoint for that navigation; the ecc-guide skill covers the same map for… |
| `/gan-build` | Run a generator/evaluator build loop for implementation tasks with bounded iterations and scoring. |
| `/gan-design` | Run a generator/evaluator design loop for frontend or visual work with bounded iterations and scoring. |
| `/harness-audit` | Run a deterministic repository harness audit and return a prioritized scorecard. Use for a deterministic overall repo-readiness scorecard; for a security-specific audit use the security-scan command. |
| `/hookify-configure` | Enable or disable hookify rules interactively |
| `/hookify-help` | Get help with the hookify system |
| `/hookify-list` | List all configured hookify rules |
| `/hookify` | Create hooks to prevent unwanted behaviors from conversation analysis or explicit instructions. Use to generate a new hook rule file from conversation analysis or a described behavior; the hookify-rules skill covers hoo… |
| `/loop-start` | Prepare a managed autonomous loop pattern with safety defaults and explicit stop conditions, then print the commands to launch and monitor it. Use to set up sequential, continuous-pr, rfc-dag, or infinite loop patterns… |
| `/loop-status` | Inspect active loop state, progress, failure signals, and recommended intervention. |
| `/orch-add-feature` | Orchestrate building a brand-new feature end to end — research, plan, TDD, review, gated commit. Wrapper that kicks off the orch-add-feature skill. |
| `/orch-build-mvp` | Orchestrate bootstrapping a working MVP from a design/spec doc — ingest, slice, scaffold, TDD, review, gated commit (reuses the GAN harness). Wrapper for the orch-build-mvp skill. |
| `/orch-change-feature` | Orchestrate altering an existing, working feature to new desired behavior — update tests to the new spec, change impl, review, gated commit. Wrapper for the orch-change-feature skill. |
| `/orch-fix-defect` | Orchestrate fixing a bug — reproduce it as a failing regression test, fix to green, review, gated commit. Wrapper for the orch-fix-defect skill. |
| `/orch-refine-code` | Orchestrate a behavior-preserving refactor — confirm tests green, restructure without changing behavior, keep green, review, gated commit. Wrapper for the orch-refine-code skill. |
| `/orch-review` | Run the orch-review native Workflow over a diff (local changes or a GitHub PR) and report blocking vs advisory findings. Surface for the orch-review workflow. Use for a native-Workflow, adversarially-verified multi-dime… |
| `/skill-create` | Analyze local git history to extract coding patterns and generate SKILL.md files. Local version of the Skill Creator GitHub App. Use to generate new skills from local git history on demand; check the skill-scout skill f… |
| `/skill-health` | Show skill portfolio health dashboard with charts and analytics. Use for the quantitative usage/success-rate dashboard; for a qualitative compliance or quality audit use the skill-stocktake skill. |
| `/skill-host-compat` | Lint ECC skills for Codex/Cursor-safe frontmatter and Claude-only substitutions before a skill PR. |
| `/token-card` | Render a token-usage stat card from local agent session logs and commit it to the repo. Invokes the token-card skill. |

## ecc-apple

Swift, SwiftUI, concorrência, Foundation Models e design iOS.  
Fonte: affaan-m/everything-claude-code (ECC)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `swift-build-resolver` | swift-build-resolver | Swift/Xcode build, compilation, and dependency error resolution specialist. Fixes swift build errors, Xcode build failures, SPM dependency issues, and code signing problems with minimal changes. Use when Swift builds fa… |
| `swift-reviewer` | swift-reviewer | Expert Swift code reviewer specializing in protocol-oriented design, value semantics, ARC memory management, Swift Concurrency, and idiomatic patterns. Use for all Swift code changes. MUST BE USED for Swift projects. |

### Skills

| Skill | Descrição |
|---|---|
| `foundation-models-on-device` | Apple FoundationModels framework for on-device LLM — text generation, guided generation with @Generable, tool calling, and snapshot streaming in iOS 26+. Use when adding on-device LLM features with Apple FoundationModel… |
| `ios-icon-gen` | Generate iOS app icons as PNG imagesets for Xcode asset catalogs from SF Symbols (5000+ Apple-native) or Iconify API (275k+ open source icons from 200+ collections). Use when generating icons, creating icon assets, addi… |
| `liquid-glass-design` | iOS 26 Liquid Glass design system — dynamic glass material with blur, reflection, and interactive morphing for SwiftUI, UIKit, and WidgetKit. Use when building iOS 26 Liquid Glass UI in SwiftUI, UIKit, or WidgetKit. |
| `swift-actor-persistence` | Thread-safe data persistence in Swift using actors — in-memory cache with file-backed storage, eliminating data races by design. Use when persisting data in Swift and a data race or thread-safety problem needs designing… |
| `swift-concurrency-6-2` | Swift 6.2 Approachable Concurrency — single-threaded by default, @concurrent for explicit background offloading, isolated conformances for main actor types. Use when adopting Swift 6.2 concurrency — offloading with @con… |
| `swift-protocol-di-testing` | Protocol-based dependency injection for testable Swift code — mock file system, network, and external APIs using focused protocols and Swift Testing. Use when Swift code needs testing and file system, network, or extern… |
| `swiftui-patterns` | SwiftUI architecture patterns, state management with @Observable, view composition, navigation, performance optimization, and modern iOS/macOS UI best practices. Use when building or reviewing SwiftUI views, @Observable… |

### Regras

`swift`

## ecc-core

Base de engenharia (ECC): planner, architect, code-reviewer, security-reviewer, TDD, refatoração, verificação, git, API design, comandos e regras comuns.  
Fonte: affaan-m/everything-claude-code (ECC)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `a11y-architect` | a11y-architect | Accessibility Architect specializing in WCAG 2.2 compliance for Web and Native platforms. Use PROACTIVELY when designing UI components, establishing design systems, or auditing code for inclusive user experiences. |
| `architect` | architect | Software architecture specialist for system design, scalability, and technical decision-making. Use PROACTIVELY when planning new features, refactoring large systems, or making architectural decisions. |
| `build-error-resolver` | build-error-resolver | Build and TypeScript error resolution specialist. Use PROACTIVELY when build fails or type errors occur. Fixes build/type errors only with minimal diffs, no architectural edits. Focuses on getting the build green quickl… |
| `code-architect` | code-architect | Designs feature architectures by analyzing existing codebase patterns and conventions, then providing implementation blueprints with concrete files, interfaces, data flow, and build order. |
| `code-explorer` | code-explorer | Deeply analyzes existing codebase features by tracing execution paths, mapping architecture layers, and documenting dependencies to inform new development. |
| `code-reviewer` | code-reviewer | Expert code review specialist. Proactively reviews code for quality, security, and maintainability. Use immediately after writing or modifying code. MUST BE USED for all code changes. |
| `code-simplifier` | code-simplifier | Simplifies and refines code for clarity, consistency, and maintainability while preserving behavior. Focus on recently modified code unless instructed otherwise. |
| `comment-analyzer` | comment-analyzer | Analyze code comments for accuracy, completeness, maintainability, and comment rot risk. |
| `commit-reviewer` | commit-reviewer | Reviews a staged diff and drafts a Conventional Commits-compliant message matching the repository's actual history norms. Use before committing, or when asked to write or check a commit message. |
| `doc-updater` | doc-updater | Documentation and codemap specialist. Use PROACTIVELY for updating codemaps and documentation. Generates docs/CODEMAPS/*, updates READMEs and guides. Backs the /update-codemaps and /update-docs commands. |
| `e2e-runner` | e2e-runner | End-to-end testing specialist using Vercel Agent Browser (preferred) with Playwright fallback. Use PROACTIVELY for generating, maintaining, and running E2E tests. Manages test journeys, quarantines flaky tests, uploads… |
| `opensource-forker` | opensource-forker | Fork any project for open-sourcing. Copies files, strips secrets and credentials (20+ patterns), replaces internal references with placeholders, generates .env.example, and cleans git history. First stage of the opensou… |
| `opensource-packager` | opensource-packager | Generate complete open-source packaging for a sanitized project. Produces CLAUDE.md, setup.sh, README.md, LICENSE, CONTRIBUTING.md, and GitHub issue templates. Makes any repo immediately usable with Claude Code. Third s… |
| `opensource-sanitizer` | opensource-sanitizer | Verify an open-source fork is fully sanitized before release. Scans for leaked secrets, PII, internal references, and dangerous files using 20+ regex patterns. Generates a PASS/FAIL/PASS-WITH-WARNINGS report. Second sta… |
| `performance-optimizer` | performance-optimizer | Performance analysis and optimization specialist. Use PROACTIVELY for identifying bottlenecks, optimizing slow code, reducing bundle sizes, and improving runtime performance. Profiling, memory leaks, render optimization… |
| `planner` | planner | Expert planning specialist for complex features and refactoring. Use PROACTIVELY when users request feature implementation, architectural changes, or complex refactoring. Automatically activated for planning tasks. |
| `pr-test-analyzer` | pr-test-analyzer | Review pull request test coverage quality and completeness, with emphasis on behavioral coverage and real bug prevention. |
| `refactor-cleaner` | refactor-cleaner | Dead code cleanup and consolidation specialist. Use PROACTIVELY for removing unused code, duplicates, and refactoring. Runs analysis tools (knip, depcheck, ts-prune) to identify dead code and safely removes it. |
| `security-reviewer` | security-reviewer | Security vulnerability detection and remediation specialist. Use PROACTIVELY after writing code that handles user input, authentication, API endpoints, or sensitive data. Flags secrets, SSRF, injection, unsafe crypto, a… |
| `silent-failure-hunter` | silent-failure-hunter | Review code for silent failures, swallowed errors, bad fallbacks, and missing error propagation. |
| `spec-miner` | spec-miner | Extracts behavioral specs from existing codebases for OpenSpec. Produces flat Requirement and Invariant blocks with structured metadata (entities, enforced, id, test anchors). Outputs openspec/specs/<capability>/spec.md… |
| `tdd-guide` | tdd-guide | Test-Driven Development specialist enforcing write-tests-first methodology. Use PROACTIVELY when writing new features, fixing bugs, or refactoring code. Ensures 80%+ test coverage. |
| `type-design-analyzer` | type-design-analyzer | Analyze type design for encapsulation, invariant expression, usefulness, and enforcement. |

### Skills

| Skill | Descrição |
|---|---|
| `accessibility` | Design, implement, and audit accessible UI to WCAG 2.2 Level AA across Web, iOS, and Android — semantic ARIA roles and labels, accessibility traits and hints, focus management, contrast, target size, and screen-reader s… |
| `api-connector-builder` | Build a new API connector or provider by matching the target repo's existing integration pattern exactly. Use when adding one more integration without inventing a second architecture. |
| `api-design` | REST API design patterns including resource naming, status codes, pagination, filtering, error responses, versioning, and rate limiting for production APIs. Use when designing or reviewing REST endpoints, resource names… |
| `architecture-decision-records` | Capture architectural decisions as numbered ADR markdown files in docs/adr/ with context, alternatives considered, consequences, and an index README. Use when the user says 'record this decision' or 'ADR this', chooses… |
| `automation-audit-ops` | Evidence-first automation inventory and overlap audit workflow for ECC. Use when the user wants to know which jobs, hooks, connectors, MCP servers, or wrappers are live, broken, redundant, or missing before fixing anyth… |
| `backend-patterns` | Backend architecture patterns, API design, database optimization, and server-side best practices for Node.js, Express, and Next.js API routes. Use when building or reviewing Node.js, Express, or Next.js API routes and t… |
| `benchmark` | Measure performance baselines and detect regressions across browser Core Web Vitals (LCP, INP, CLS, page weight), API endpoint latency percentiles, and build/test feedback times, with before/after comparison stored in g… |
| `benchmark-methodology` | Score a scoped competitor set into comparable profile cards: nine weighted dimensions (positioning, voice, visual craft, offer packaging, evidence, enterprise-readiness, thought leadership, pricing, client tension) with… |
| `benchmark-optimization-loop` | Turn a user's improvement goal into a bounded benchmark-guided loop: define success and hard constraints, establish a baseline, test one-hypothesis variants, and promote the best measured admissible result with reproduc… |
| `blueprint` | Turn a one-line objective into a step-by-step construction plan for multi-session, multi-agent engineering projects: one-PR-sized steps with self-contained context briefs, dependency graph with parallel-step detection,… |
| `brownfield-retrospective` | Run the ECC engineering process retroactively against an existing project slice. Audit current state, reconstruct past decisions, produce a four-axis gap register (thinking, coding practice, missing features, technology… |
| `browser-qa` | Run automated post-deploy UI verification with a browser automation MCP (claude-in-chrome, Playwright, or Puppeteer): console-error and Core Web Vitals smoke checks, form and auth-flow interaction tests, screenshot visu… |
| `change-impact` | Perform evidence-backed impact analysis before changing code, data, interfaces, or governance documents, then compare the planned impact with the actual diff after implementation. Covers call paths, data and schema, API… |
| `click-path-audit` | Trace every user-facing button/touchpoint through its full state change sequence to find bugs where functions individually work but cancel each other out, produce wrong final state, or leave the UI in an inconsistent st… |
| `code-tour` | Create CodeTour `.tour` files — persona-targeted, step-by-step walkthroughs with real file and line anchors. Use for onboarding tours, architecture walkthroughs, PR tours, RCA tours, and structured "explain how this wor… |
| `codebase-onboarding` | Analyze an unfamiliar codebase and generate a structured onboarding guide with architecture map, key entry points, conventions, and a starter CLAUDE.md. Use when joining a new project or setting up Claude Code for the f… |
| `codehealth-mcp` | Real-time structural Code Health via CodeScene MCP — review before edits, verify score deltas after changes, gate commits and PRs. Use when reviewing code quality, refactoring, checking if AI changes degraded a file, or… |
| `coding-standards` | Baseline cross-project coding conventions for naming, readability, immutability, and code-quality review. Use detailed frontend or backend skills for framework-specific patterns. Use when reviewing code quality or namin… |
| `config-gc` | Garbage collection for your Claude Code configuration. Periodically scans ~/.claude (skills, memory, hooks, permissions, MCP servers, caches) for redundant, stale, orphaned, or low-value items, then walks the user throu… |
| `config-health` | Runtime configuration integrity monitoring for Claude Code. Detects config drift, rule staleness, and hook wiring gaps at startup, with an optional per-tool mode. Complements delivery-gate with startup soft monitoring. |
| `content-hash-cache-pattern` | Cache expensive file processing results using SHA-256 content hashes — path-independent, auto-invalidating, with service layer separation. Use when repeated file processing is slow and results should be cached and inval… |
| `context-and-decisions` | Govern stable domain context with a narrowly scoped CONTEXT.md when needed, and route hard-to-reverse decisions to ECC's existing architecture-decision-records skill. Use when domain terms require repeated explanation,… |
| `contract-first` | Coordinate frontend/backend or service-to-service work through one authoritative machine-checkable contract (OpenAPI, AsyncAPI, Protocol Buffers, or JSON Schema), with generated consumer types and contract-verified inte… |
| `conventional-commit-review` | Reviews staged changes and drafts a Conventional Commits-compliant commit message with the right type, scope, and length. Use before committing, or when the user asks to write, fix, or review a commit message. |
| `cost-tracking` | Track and report Claude Code token usage, spending, and budgets from the local ECC cost-tracker metrics log. Use when the user asks about costs, spending, usage, tokens, budgets, or cost breakdowns by model, session, or… |
| `counterparty-channel-discipline` | Per-channel strict prompts, mention gating, silent observation, and a communication autonomy policy for agents that sit in shared channels with external counterparties. Use when an agent joins group chats, shared channe… |
| `dashboard-builder` | Build monitoring dashboards that answer real operator questions for Grafana, SigNoz, and similar platforms. Use when turning metrics into a working dashboard instead of a vanity board. |
| `data-scraper-agent` | Build a fully automated AI-powered data collection agent for any public source — job boards, prices, news, GitHub, sports, anything. Runs on a schedule, enriches data with a free LLM (Gemini Flash), stores results in No… |
| `data-throughput-accelerator` | Diagnose and accelerate large data movement — ingestion, backfill, export, ETL, warehouse loading, manifest catch-up, and table synchronization — by isolating the true bottleneck, benchmarking variants, and codifying th… |
| `delivery-gate` | Stop hook that blocks Claude from finishing until quality checks pass. Detects rationalization patterns (surface text heuristics), stale learning logs (filesystem mtime), and low disk space. Complements self-audit by me… |
| `design-system` | Generate a design system from an existing codebase or audit one for visual consistency: extract tokens (colors, typography, spacing, shadows) into design-tokens.json and CSS custom properties with DESIGN.md rationale an… |
| `dev-team` | Simulate a collaborative dev team session where multiple role-based personas (PM, Architect, Developer, QA) respond to the same problem together in one session. Use when designing a feature, reviewing a proposal, or onb… |
| `docs-governance` | Route broad documentation-governance requests to existing ECC skills and run an opt-in, read-only audit of mapped documentation roles, links, ADR indexes, and evidence references. Use when a user asks for documentation… |
| `e2e-testing` | Playwright E2E testing patterns, Page Object Model, configuration, CI/CD integration, artifact management, and flaky test strategies. Use when writing Playwright tests, structuring page objects, or fixing flaky E2E runs… |
| `error-handling` | Patterns for robust error handling across TypeScript, Python, and Go. Covers typed errors, error boundaries, retries, circuit breakers, and user-facing error messages. Use when designing error types, retries, circuit br… |
| `frontend-design-direction` | Set an ECC-specific frontend design direction for production UI work. Use when building or improving websites, dashboards, applications, components, landing pages, visual tools, or any web UI that needs stronger product… |
| `gateguard` | PreToolUse fact-forcing gate that denies the first Edit/Write/Bash (including MultiEdit and NotebookEdit) attempt until the agent presents concrete facts (importers, data schemas, verbatim user instruction), then allows… |
| `git-workflow` | Git workflow patterns including branching strategies, commit conventions, keeping history clean and readable, tidying local commits before merging, merge vs rebase, conflict resolution, and collaborative development bes… |
| `github-ops` | GitHub repository operations, automation, and management. Issue triage, PR management, CI/CD operations, release management, and security monitoring using the gh CLI. Use when the user wants to manage GitHub issues, PRs… |
| `hexagonal-architecture` | Design, implement, and refactor Ports & Adapters systems with clear domain boundaries, dependency inversion, and testable use-case orchestration across TypeScript, Java, Kotlin, and Go services. Use when introducing or… |
| `i18n-sync` | Translate and synchronize application JSON locale files using source-key usage, project terminology, and focused validation. Use when adding keys or languages, updating source copy, or reviewing missing and stale transl… |
| `inherit-legacy-style` | Prevent AI style drift on legacy projects by scanning the codebase for implicit conventions, resolving conflicts with the operator one at a time, and writing an enforceable .ai-style-rules.md (Golden Files, naming rules… |
| `intent-driven-development` | Turn ambiguous or high-impact product and engineering changes into scoped, verifiable acceptance criteria before or alongside implementation. Use when a user asks to clarify a feature, define acceptance criteria, de-ris… |
| `issue-review` | Review a GitHub issue the way /code-review reviews a PR. Fetches the issue with the gh CLI, checks the report against the current codebase, searches for duplicates and prior fixes, scores completeness, assigns severity,… |
| `jira-integration` | Retrieves Jira tickets, analyzes requirements, updates ticket status, adds comments, or transitions issues via MCP or direct REST API patterns. |
| `knowledge-ops` | Knowledge base management, ingestion, sync, and retrieval across multiple storage layers (local files, MCP memory, vector stores, Git repos). Use when the user wants to save, organize, sync, deduplicate, or search acros… |
| `latency-critical-systems` | Optimize and verify latency-sensitive systems — realtime dashboards, market data feeds, streaming agents, execution gateways, queues, and caches — by tracking p50/p95/p99 latency, freshness age, and queue depth, mapping… |
| `living-docs-governance` | Keep a long-lived project's documentation from rotting by assigning existing project docs clear constitution, map, status, and history roles, then wiring the active agent harness to those canonical sources. Use in the m… |
| `make-interfaces-feel-better` | Apply concrete design-engineering details that make interfaces feel polished. Use when reviewing or improving UI spacing, typography, borders, shadows, motion, hit areas, icons, text wrapping, and interaction states. |
| `module-governance` | Establish or maintain a business module's local agent instructions, domain-context links, and interface ownership when implementing a new module or changing its responsibilities. Reuse project-level rules and existing E… |
| `module-regression` | Govern cross-module regression in large repositories with a REGRESSION.md ledger that records each module's downstream consumers and executable acceptance command. After a change, run the changed module and every affect… |
| `nutrient-document-processing` | Process, convert, OCR, extract, redact, sign, and fill documents using the Nutrient DWS API. Works with PDFs, DOCX, XLSX, PPTX, HTML, and images. Use when converting, OCRing, extracting from, redacting, signing, or fill… |
| `opensource-pipeline` | Open-source pipeline: fork, sanitize, and package private projects for safe public release. Chains 3 agents (forker, sanitizer, packager). Triggers: '/opensource', 'open source this', 'make this public', 'prepare for op… |
| `operator-approval-loop` | Operator approval contract with internal filing notices for agent-drafted outbound messages, hashed drafts, epoch-keyed decisions, durable delivery claims and receipts, and a pre-draft baseline gate. Use when an agent d… |
| `plan-canvas` | Open plans and HTML artifacts in a local browser canvas where the human annotates elements, chats, and approves or requests changes without leaving the page. Use when presenting a plan for review, or when feedback like… |
| `production-audit` | Local-evidence production readiness audit for shipped apps, pre-launch reviews, post-merge checks, and "what breaks in prod?" questions without sending repo data to an external audit service. Use when auditing productio… |
| `project-flow-ops` | Operate execution flow across GitHub and Linear by triaging issues and pull requests, linking active work, and keeping GitHub public-facing while Linear remains the internal execution layer. Use when the user wants back… |
| `recursive-decision-ledger` | Run repeated rollouts ("Prime Gauss" style recursive prompting) while keeping an append-only decision ledger of trials, marks, coherence checks, and promotion gates, so recursive confidence never auto-approves live trad… |
| `repo-scan` | Bootstrap pointer that installs the external repo-scan skill from a pinned, reviewable commit. Use when repo-scan must be installed before running its cross-stack source-code asset audit; this ECC pointer does not perfo… |
| `safety-guard` | Guard against destructive operations with three modes: Careful intercepts dangerous commands (rm -rf, git push --force, DROP TABLE) for confirmation, Freeze locks writes to one directory, and Guard combines both. Adviso… |
| `search-first` | Research-before-coding workflow: search npm/PyPI, MCP servers, skills, and GitHub for existing tools before writing custom code, then adopt, extend, or build. Launches the researcher agent for non-trivial needs. Use whe… |
| `security-bounty-hunter` | Hunt for exploitable, bounty-worthy security issues in repositories. Focuses on remotely reachable vulnerabilities that qualify for real reports instead of noisy local-only findings. Use when hunting reportable, remotel… |
| `security-review` | Security review checklist and patterns for adding authentication, handling user input, managing secrets, creating API endpoints, or implementing payment and sensitive features. |
| `security-scan` | Scan your Claude Code configuration (.claude/ directory) for security vulnerabilities, misconfigurations, and injection risks using AgentShield. Checks CLAUDE.md, settings.json, MCP servers, hooks, and agent definitions… |
| `story-lifecycle` | Manage a file-based epic → story → sprint development loop without requiring an external project management tool. Creates and tracks epics, breaks them into user stories, assigns them to sprints, and drives implementati… |
| `taste` | Creative-direction layer for music videos and short-form edits in the angelcore / cloud-trance / hyperpop family — a named-genre aesthetic vocabulary, mood + color + light system, beat-synced editing grammar, and a pipe… |
| `taste-application` | Generate new video against a distilled style pack and cut it into a finished piece - plan takes from the reference's cut rhythm, generate on fal, grade with the pack's measured LUT, cut at the measured cadence, weave in… |
| `taste-distillation` | Measure a set of reference videos into a reusable style pack - colour grade as a 3D LUT, cut rhythm as a shot-length distribution, hero stills, screen-blend overlay plates, and a text spec for a generative model. Use wh… |
| `tdd-workflow` | Test-driven development workflow: write a failing test first, watch it fail, implement the smallest change to green, then refactor with 80%+ coverage across unit, integration, and E2E tests. Use when writing a new featu… |
| `terminal-opener` | Open an executable and its argument array in a visible terminal window through a reusable, shell-free launch plan with dry-run, JSON, capability detection, detached fallback, and standalone recovery modes. Use when Code… |
| `terminal-ops` | Evidence-first repo execution workflow for ECC. Use when the user wants a command run, a repo checked, a CI failure debugged, or a narrow fix pushed with exact proof of what was executed and verified. |
| `test-collaboration` | Inventory and govern a project's test assets. Connect requirements, business rules, risks, bugs, and cross-boundary contracts to stable TEST-IDs and executable evidence in the repository's existing test registry or TEST… |
| `ui-canvas` | Preview a UI component mockup in a local browser canvas where the human directly edits it (move, resize, edit text, delete, restyle), switches mobile/desktop/custom viewports, tests it, chats with you, and clicks Save a… |
| `unified-notifications-ops` | Operate notifications as one ECC-native workflow across GitHub, Linear, desktop alerts, hooks, and connected communication surfaces. Use when the real problem is alert routing, deduplication, escalation, or inbox collap… |
| `verification-loop` | Run a six-phase verification of a Claude Code session's work — build, type check, lint, tests with coverage, security grep, and diff review — then produce a PASS/FAIL verification report. Use when verifying work after c… |
| `web-perimeter-owasp-2025-audit` | Passive, non-destructive web perimeter security auditing mapped to OWASP Top 10:2025 surface leads, CDN Unkeyed Header Web Cache Poisoning (X-Forwarded-Host), supply chain manifest exposure, git object dumping preventio… |
| `windows-desktop-e2e` | E2E testing for Windows native desktop apps (WPF, WinForms, Win32/MFC, Qt) using pywinauto and Windows UI Automation. Use when writing E2E tests for a Windows native desktop app with pywinauto or UI Automation. |
| `workspace-surface-audit` | Audit the active repo, MCP servers, plugins, connectors, env surfaces, and harness setup, then recommend the highest-value ECC-native skills, hooks, agents, and operator workflows. Use when the user wants help setting u… |

### Comandos (slash)

| Comando | Descrição |
|---|---|
| `/aside` | Answer a quick side question without interrupting or losing context from the current task. Resume work automatically after answering. |
| `/astra-review` | Send Claude-written code to GPT-6-Astra (ChatGPT, via Codex CLI) for an independent cross-provider review, then fix what it finds. |
| `/auto-update` | Pull the latest ECC repo changes and reinstall the current managed targets. |
| `/build-fix` | Detect the project build system and incrementally fix build/type errors with minimal safe changes. |
| `/checkpoint` | Create, verify, or list workflow checkpoints after running verification checks. |
| `/code-review` | Code review — local uncommitted changes or GitHub PR (pass PR number/URL for PR mode). Use for a step-by-step PRP-style checklist review; for a multi-agent pass use /review-pr, and for the adversarially-verified Workflo… |
| `/cost-report` | Generate a local Claude Code cost report from the ECC cost-tracker metrics log. Use for a terminal summary or CSV export of tracked spend; the cost-tracking skill covers the same metrics log for on-demand cost/budget qu… |
| `/epic-claim` | Claim an epic issue, stamp coordination state, and sync local ownership. |
| `/epic-decompose` | Break an epic into task children without creating task branches. |
| `/epic-publish` | Publish a validated epic update back to the issue and local cache. |
| `/epic-review` | Mark epic review requested, approved, or changes requested. |
| `/epic-sync` | Sync epic issue bodies, labels, and local coordination snapshots from GitHub. |
| `/epic-unblock` | Sweep blocked epic issues and reopen anything whose dependencies are closed. |
| `/epic-validate` | Validate epic readiness, dependencies, and coordination policy. |
| `/evolve` | Analyze instincts and suggest or generate evolved structures |
| `/feature-dev` | Guided feature development with codebase understanding and architecture focus |
| `/instinct-export` | Export instincts from project/global scope to a file |
| `/instinct-import` | Import instincts from file or URL into project/global scope |
| `/instinct-status` | Show learned instincts (project + global) with confidence |
| `/issue-review` | Review a GitHub issue the way /code-review reviews a PR — verify the report against the codebase, find duplicates and prior fixes, score completeness, assign severity, and draft a reply. Posting is opt-in. Pass an issue… |
| `/jira` | Retrieve a Jira ticket, analyze requirements, update status, or add comments. Uses the jira-integration skill and MCP or REST API. |
| `/learn-eval` | Extract reusable patterns from the session, self-evaluate quality before saving, and determine the right save location (Global vs Project). |
| `/learn` | Extract reusable patterns from the current session and save them as candidate skills or guidance. Use to review a session on demand and persist an approved skill file; continuous-learning-v2 is a separate, configurable… |
| `/model-route` | Recommend the best model tier for the current task based on complexity, risk, and budget. |
| `/multi-backend` | Run a backend-focused multi-model workflow for APIs, algorithms, data, and business logic. |
| `/multi-execute` | Execute a multi-model implementation plan while preserving Claude as the only filesystem writer. |
| `/multi-frontend` | Run a frontend-focused multi-model workflow for components, layouts, animation, and UI polish. |
| `/multi-plan` | Create a multi-model (Codex + Antigravity) implementation plan without modifying production code. Requires the external ccg-workflow runtime, not part of the base ECC install (see Prerequisite below). Use when the user… |
| `/multi-workflow` | Run a full multi-model development workflow with research, planning, execution, optimization, and review. |
| `/plan-canvas` | Open a plan or HTML artifact in the browser Plan Canvas for annotate-and-approve review. This is a thin slash-command entrypoint over the plan-canvas skill, which covers the full workflow and rules. |
| `/plan-prd` | Generate a lean, problem-first PRD and hand off to /plan for implementation planning. |
| `/plan` | Restate requirements, assess risks, and create step-by-step implementation plan. WAIT for user CONFIRM before touching any code. Use for a single-model inline or PRD-driven implementation plan; for a dual-model (Codex/A… |
| `/pm2` | Analyze a project and generate PM2 service commands for detected frontend, backend, or database services. |
| `/pr` | Create a GitHub PR from current branch with unpushed commits — discovers templates, analyzes changes, pushes |
| `/project-init` | Detect a project's stack and produce a dry-run ECC onboarding plan using the repository's install manifests and stack mappings. Use to onboard ECC into a target project via a reviewable dry-run plan; for general feature… |
| `/projects` | List known projects and their instinct statistics |
| `/promote` | Promote project-scoped instincts to global scope |
| `/prp-commit` | Quick commit with natural language file targeting — describe what to commit in plain English |
| `/prp-implement` | Execute an implementation plan with rigorous validation loops |
| `/prp-plan` | Create comprehensive feature implementation plan with codebase analysis and pattern extraction |
| `/prp-pr` | Alias of /pr for the PRP workflow series. Use when creating a pull request mid-PRP workflow; otherwise use /pr. |
| `/prp-prd` | Interactive PRD generator - problem-first, hypothesis-driven product spec with back-and-forth questioning |
| `/prune` | Delete pending instincts older than 30 days that were never promoted. Thin CLI wrapper for continuous-learning-v2's instinct-cli.py prune command; use to clean up stale pending instincts that were never reviewed or prom… |
| `/quality-gate` | Run the ECC formatter quality gate for a single file and report remediation steps. |
| `/refactor-clean` | Safely identify and remove dead code with verification after each change. |
| `/resume-session` | Load the most recent session file from ~/.claude/session-data/ and resume work with full context from where the last session ended. |
| `/review-pr` | Comprehensive PR review using specialized agents (code-reviewer, comment-analyzer, pr-test-analyzer, silent-failure-hunter, type-design-analyzer, code-simplifier). Use for a multi-agent PR review pass; for the adversari… |
| `/santa-loop` | Adversarial dual-review convergence loop — two independent model reviewers must both approve before code ships. Use for the CLI-driven version of this loop; wraps the santa-method skill. |
| `/save-session` | Save current session state to a dated file in ~/.claude/session-data/ so work can be resumed in a future session with full context. |
| `/security-scan` | Run AgentShield against agent, hook, MCP, permission, and secret surfaces. This is the slash-command entrypoint for that audit; prefer the security-scan skill for the same AgentShield audit in conversation. |
| `/sessions` | Manage Claude Code session history, aliases, and session metadata. |
| `/setup-pm` | Configure your preferred package manager (npm/pnpm/yarn/bun) |
| `/test-coverage` | Analyze coverage, identify gaps, and generate missing tests toward the target threshold. |
| `/ui-canvas` | Preview a UI component mockup in the browser UI Canvas where the user hand-edits it (move, resize, text, delete, restyle), tests it across viewports, chats with you, and clicks Save and Finish; you then build the export… |
| `/update-codemaps` | Scan project structure and generate token-lean architecture codemaps. |
| `/update-docs` | Sync documentation from source-of-truth files such as scripts, schemas, routes, and exports. |

### Regras

`common`

## ecc-cpp

C++: padrões, testes, revisor e resolvedor de build.  
Fonte: affaan-m/everything-claude-code (ECC)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `cpp-build-resolver` | cpp-build-resolver | C++ build, CMake, and compilation error resolution specialist. Fixes build errors, linker issues, and template errors with minimal changes. Use when C++ builds fail. |
| `cpp-reviewer` | cpp-reviewer | Expert C++ code reviewer specializing in memory safety, modern C++ idioms, concurrency, and performance. Use for all C++ code changes. MUST BE USED for C++ projects. |

### Skills

| Skill | Descrição |
|---|---|
| `cpp-coding-standards` | C++ coding standards based on the C++ Core Guidelines (isocpp.github.io). Use when writing, reviewing, or refactoring C++ code to enforce modern, safe, and idiomatic practices. |
| `cpp-testing` | Use only when writing/updating/fixing C++ tests, configuring GoogleTest/CTest, diagnosing failing or flaky tests, or adding coverage/sanitizers. |

### Comandos (slash)

| Comando | Descrição |
|---|---|
| `/cpp-build` | Fix C++ build errors, CMake issues, and linker problems incrementally. Invokes the cpp-build-resolver agent for minimal, surgical fixes. |
| `/cpp-review` | Comprehensive C++ code review for memory safety, modern C++ idioms, concurrency, and security. Invokes the cpp-reviewer agent. |
| `/cpp-test` | Enforce TDD workflow for C++. Write GoogleTest tests first, then implement. Verify coverage with gcov/lcov. |

### Regras

`cpp`

## ecc-dados

Bancos de dados: Postgres, MySQL, Redis, ClickHouse, Prisma, migrações.  
Fonte: affaan-m/everything-claude-code (ECC)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `database-reviewer` | database-reviewer | PostgreSQL database specialist for query optimization, schema design, security, and performance. Use PROACTIVELY when writing SQL, creating migrations, designing schemas, or troubleshooting database performance. Incorpo… |

### Skills

| Skill | Descrição |
|---|---|
| `clickhouse-io` | ClickHouse database patterns, query optimization, analytics, and data engineering best practices for high-performance analytical workloads. Use when writing ClickHouse schemas or queries, or when an analytical query is… |
| `database-migrations` | Safe, reversible database migration patterns: forward-only production changes, expand-contract zero-downtime renames, concurrent indexes, batched backfills, and per-tool workflows for PostgreSQL, Prisma, Drizzle, Kysely… |
| `mysql-patterns` | MySQL and MariaDB schema, query, indexing, transaction, replication, and connection-pool patterns for production backends. Use when designing MySQL or MariaDB schemas and indexes, or when a query, transaction, or replic… |
| `postgres-patterns` | PostgreSQL database patterns for query optimization, schema design, indexing, and security. Based on Supabase best practices. Use when designing PostgreSQL schemas, indexes, or RLS policies, or when a query is too slow. |
| `prisma-patterns` | Prisma ORM patterns for TypeScript backends — schema design, query optimization, transactions, pagination, and critical traps like updateMany returning count not records, $transaction timeouts, migrate dev resetting the… |
| `redis-patterns` | Redis data structure patterns, caching strategies, distributed locks, rate limiting, pub/sub, and connection management for production applications. Use when adding caching, a distributed lock, rate limiting, or pub/sub… |

## ecc-dotnet

C#, F# e .NET.  
Fonte: affaan-m/everything-claude-code (ECC)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `csharp-reviewer` | csharp-reviewer | Expert C# code reviewer specializing in .NET conventions, async patterns, security, nullable reference types, and performance. Use for all C# code changes. MUST BE USED for C# projects. |
| `fsharp-reviewer` | fsharp-reviewer | Expert F# code reviewer specializing in functional idioms, type safety, pattern matching, computation expressions, and performance. Use for all F# code changes. MUST BE USED for F# projects. |

### Skills

| Skill | Descrição |
|---|---|
| `csharp-testing` | C# and .NET testing patterns with xUnit, FluentAssertions, mocking, integration tests, and test organization best practices. Use when writing or reviewing xUnit tests, mocks, or integration tests in a C# / .NET project. |
| `dotnet-patterns` | Idiomatic C# and .NET patterns, conventions, dependency injection, async/await, and best practices for building robust, maintainable .NET applications. Use when writing or reviewing C# / .NET code — DI, async, or genera… |
| `fsharp-testing` | F# testing patterns with xUnit, FsUnit, Unquote, FsCheck property-based testing, integration tests, and test organization best practices. Use when writing F# tests with xUnit, FsUnit, Unquote, or FsCheck. |

### Regras

`csharp`, `fsharp`

## ecc-extras

Itens de nicho: localização (bengali, yoruba), tradução de documentos de visto, assuntos diversos.  
Fonte: affaan-m/everything-claude-code (ECC)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `bengali-reviewer` | bengali-reviewer | Reviews code handling Bengali (Bangla) text for Unicode correctness, proper normalization, script-aware processing, and internationalization best practices. Use when code processes, displays, or stores Bengali text. |

### Skills

| Skill | Descrição |
|---|---|
| `bengali-nlp` | Bengali (Bangla) text processing patterns including Unicode normalization, script detection, tokenization, conjunct handling, and Bangla-specific NLP best practices for AI applications. |
| `visa-doc-translate` | Translate visa document images (bank deposit, employment, income, and retirement certificates; HEIC, PNG, or JPG) into English via OCR and produce a bilingual PDF pairing the original image with a formatted certified-st… |
| `yoruba-localization-testing` | Test Yoruba (yo) and English bilingual interfaces for tone marks, underdots, Unicode normalization, translation fallback, and accessibility. |

## ecc-flutter

Dart, Flutter e HarmonyOS/ArkTS.  
Fonte: affaan-m/everything-claude-code (ECC)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `dart-build-resolver` | dart-build-resolver | Dart/Flutter build, analysis, and dependency error resolution specialist. Fixes `dart analyze` errors, Flutter compilation failures, pub dependency conflicts, and build_runner issues with minimal, surgical changes. Use… |
| `flutter-reviewer` | flutter-reviewer | Flutter and Dart code reviewer. Reviews Flutter code for widget best practices, state management patterns, Dart idioms, performance pitfalls, accessibility, and clean architecture violations. Library-agnostic — works wi… |
| `harmonyos-app-resolver` | harmonyos-app-resolver | HarmonyOS application development expert specializing in ArkTS and ArkUI. Reviews code for V2 state management compliance, Navigation routing patterns, API usage, and performance best practices. Use for HarmonyOS/OpenHa… |

### Skills

| Skill | Descrição |
|---|---|
| `dart-flutter-patterns` | Production-ready Dart and Flutter patterns covering null safety, immutable state with Freezed, async composition, widget architecture, state management (BLoC, Riverpod, Provider), GoRouter navigation with auth guards, D… |
| `flutter-dart-code-review` | Library-agnostic Flutter/Dart code review checklist covering widget best practices, state management patterns (BLoC, Riverpod, Provider, GetX, MobX, Signals), Dart idioms, performance, accessibility, security, and clean… |

### Comandos (slash)

| Comando | Descrição |
|---|---|
| `/flutter-build` | Fix Dart analyzer errors and Flutter build failures incrementally. Invokes the dart-build-resolver agent for minimal, surgical fixes. |
| `/flutter-review` | Review Flutter/Dart code for idiomatic patterns, widget best practices, state management, performance, accessibility, and security. Invokes the flutter-reviewer agent. |
| `/flutter-test` | Run Flutter/Dart tests, report failures, and incrementally fix test issues. Covers unit, widget, golden, and integration tests. |

### Regras

`arkts`, `dart`

## ecc-gamedev

Godot e GDScript.  
Fonte: affaan-m/everything-claude-code (ECC)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `gdscript-reviewer` | gdscript-reviewer | Expert GDScript and Godot 4 code reviewer specializing in static typing, scene and node design, signals, lifecycle safety, resources, and performance. Use for all GDScript changes. MUST BE USED for Godot projects. |

### Skills

| Skill | Descrição |
|---|---|
| `godot-patterns` | Idiomatic Godot 4 GDScript patterns - static typing, scene and node design, signals, resources, autoloads, input, and lifecycle safety. Use when writing or reviewing GDScript, designing scenes, or deciding where game st… |
| `godot-testing` | Testing Godot 4 GDScript projects - a zero-dependency headless check scene, gdUnit4 and GUT suites, scene-runner tests, signal assertions, and CI commands. Use when adding tests to a Godot project, setting up CI, or pro… |

## ecc-go

Go: padrões, testes, revisor e resolvedor de build.  
Fonte: affaan-m/everything-claude-code (ECC)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `go-build-resolver` | go-build-resolver | Go build, vet, and compilation error resolution specialist. Fixes build errors, go vet issues, and linter warnings with minimal changes. Use when Go builds fail. |
| `go-reviewer` | go-reviewer | Expert Go code reviewer specializing in idiomatic Go, concurrency patterns, error handling, and performance. Use for all Go code changes. MUST BE USED for Go projects. |

### Skills

| Skill | Descrição |
|---|---|
| `golang-patterns` | Idiomatic Go patterns, best practices, and conventions for building robust, efficient, and maintainable Go applications. Use when writing or reviewing Go code and idiomatic structure or conventions are in question. |
| `golang-testing` | Go testing patterns including table-driven tests, subtests, benchmarks, fuzzing, and test coverage. Follows TDD methodology with idiomatic Go practices. Use when writing Go tests — table-driven cases, subtests, benchmar… |

### Comandos (slash)

| Comando | Descrição |
|---|---|
| `/go-build` | Fix Go build errors, go vet warnings, and linter issues incrementally. Invokes the go-build-resolver agent for minimal, surgical fixes. |
| `/go-review` | Comprehensive Go code review for idiomatic patterns, concurrency safety, error handling, and security. Invokes the go-reviewer agent. |
| `/go-test` | Enforce TDD workflow for Go. Write table-driven tests first, then implement. Verify 80%+ coverage with go test -cover. |

### Regras

`golang`

## ecc-infra

Docker, Kubernetes, Terraform, deploy, homelab e redes.  
Fonte: affaan-m/everything-claude-code (ECC)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `homelab-architect` | homelab-architect | Designs home and small-lab network plans from hardware inventory, goals, and operator experience level, with safe staged changes and rollback guidance. |
| `network-architect` | network-architect | Designs enterprise or multi-site network architecture from requirements, using existing network skills for focused routing, validation, automation, and troubleshooting detail. |
| `network-config-reviewer` | network-config-reviewer | Reviews router and switch configurations for security, correctness, stale references, risky change-window commands, and missing operational guardrails. |
| `network-troubleshooter` | network-troubleshooter | Diagnoses network connectivity, routing, DNS, interface, and policy symptoms with a read-only OSI-layer workflow and evidence-backed root cause summary. |

### Skills

| Skill | Descrição |
|---|---|
| `canary-watch` | Monitors and verifies deployed URLs after releases by checking HTTP endpoints, SSE streams, static assets, console errors, and performance regressions after deploys, merges, or dependency upgrades. Smoke, canary, and po… |
| `cisco-ios-patterns` | Cisco IOS and IOS-XE review patterns for show commands, config hierarchy, wildcard masks, ACL placement, interface hygiene, and safe change-window verification. Use when reading, writing, or reviewing Cisco IOS / IOS-XE… |
| `deployment-patterns` | Deployment workflows, CI/CD pipeline patterns, Docker containerization, health checks, rollback strategies, and production readiness checklists for web applications. Use when setting up CI/CD, containerizing an app, or… |
| `docker-patterns` | Docker and Docker Compose patterns for local development, hardened CLI installer harnesses, container security, networking, volumes, and multi-service orchestration. Use when creating or reviewing Dockerfiles and Compos… |
| `flox-environments` | Create reproducible, cross-platform (macOS/Linux) development environments with Flox, a declarative Nix-based environment manager. Use when setting up project toolchains, installing system-level dependencies (compilers,… |
| `homelab-network-readiness` | Readiness checklist for homelab VLAN segmentation, local DNS filtering (Pi-hole, AdGuard Home), and WireGuard-style remote access. Use when planning or reviewing home network changes — splitting a flat network into trus… |
| `homelab-network-setup` | Practical home and homelab network planning for gateways, switches, access points, IP ranges, DHCP reservations, DNS, cabling, and common beginner mistakes. Use when planning or fixing a home or homelab network — gatewa… |
| `homelab-pihole-dns` | Pi-hole installation, blocklist management, DNS-over-HTTPS setup, DHCP integration, local DNS records, and troubleshooting broken DNS resolution on a home network. Use when the task explicitly involves Pi-hole — install… |
| `homelab-vlan-segmentation` | Segmenting home networks into VLANs for IoT, guest, trusted, and server traffic using UniFi, pfSense/OPNsense, and MikroTik — including switch trunk config, firewall rules, and wireless SSID mapping. Use when splitting… |
| `homelab-wireguard-vpn` | WireGuard VPN server setup, peer configuration, key generation, split tunneling vs full tunnel routing, and remote access to a home network from mobile and laptop clients. Use when setting up WireGuard for remote access… |
| `kubernetes-patterns` | Kubernetes workload patterns, resource management, RBAC, probes, autoscaling, ConfigMap/Secret handling, and kubectl debugging for production-grade deployments. Use when writing or reviewing Kubernetes manifests, or deb… |
| `netmiko-ssh-automation` | Safe Python Netmiko patterns for read-only collection, bounded batch SSH, TextFSM parsing, guarded config changes, timeouts, and network automation error handling. Use when automating network device access with Python N… |
| `network-bgp-diagnostics` | Diagnostics-only BGP troubleshooting patterns for neighbor state, route exchange, prefix policy, AS path inspection, and safe evidence collection. Use when a BGP neighbor is down, routes are missing, or prefix policy an… |
| `network-config-validation` | Pre-deployment checks for router and switch configuration, including dangerous commands, duplicate addresses, subnet overlaps, stale references, management-plane risk, and IOS-style security hygiene. Use when reviewing… |
| `network-interface-health` | Diagnose interface errors, drops, CRCs, duplex mismatches, flapping, speed negotiation issues, and counter trends on routers, switches, and Linux hosts. Use when an interface shows errors, drops, CRCs, flapping, or a du… |
| `terraform-patterns` | Terraform and OpenTofu infrastructure-as-code patterns for project layout, remote state, modules, variables, secrets, safe plan/apply workflows, and CI. Use when writing or reviewing .tf files, structuring modules or en… |
| `uncloud` | Use when managing an Uncloud cluster — deploying services, configuring Caddy ingress, adding static proxy routes for non-cluster devices, publishing ports, scaling, inspecting logs, or managing machines and volumes with… |

## ecc-javascript

TypeScript, React, Next.js, Vue/Nuxt, Angular, Vite, Bun, NestJS, React Native.  
Fonte: affaan-m/everything-claude-code (ECC)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `react-build-resolver` | react-build-resolver | Diagnose and fix React build failures across Vite, webpack, Next.js, CRA, Parcel, esbuild, and Bun. Handles JSX/TSX compile errors, hydration mismatches, server/client component boundary failures, missing types, and bun… |
| `react-reviewer` | react-reviewer | Expert React/JSX code reviewer specializing in hook correctness, render performance, server/client component boundaries, accessibility, and React-specific security. Use for any change touching .tsx/.jsx files or React c… |
| `typescript-reviewer` | typescript-reviewer | Expert TypeScript/JavaScript code reviewer specializing in type safety, async correctness, Node/web security, and idiomatic patterns. Use for all TypeScript and JavaScript code changes. MUST BE USED for TypeScript/JavaS… |
| `vue-reviewer` | vue-reviewer | Expert Vue.js code reviewer specializing in Composition API correctness, reactivity pitfalls, component architecture, template security, and Vue-specific performance. Use for any change touching .vue, .ts/.js files with… |

### Skills

| Skill | Descrição |
|---|---|
| `angular-developer` | Generates Angular code and provides architectural guidance. Trigger when creating projects, components, or services, or for best practices on reactivity (signals, linkedSignal, resource), forms, dependency injection, ro… |
| `bun-runtime` | Bun as runtime, package manager, bundler, and test runner. When to choose Bun vs Node, migration notes, and Vercel support. |
| `frontend-a11y` | Accessibility patterns for React and Next.js — semantic HTML, ARIA attributes, form labeling, keyboard navigation, focus management, and screen reader support. Use when building or reviewing forms, modals, dropdowns, to… |
| `frontend-patterns` | Frontend development patterns for React, Next.js, state management, performance optimization, and UI best practices. Use when building or reviewing React or Next.js components, state, or render performance. |
| `nestjs-patterns` | NestJS architecture patterns for modules, controllers, providers, DTO validation, guards, interceptors, config, and production-grade TypeScript backends. Use when building or reviewing a NestJS backend — modules, provid… |
| `nextjs-turbopack` | Next.js 16+ and Turbopack guidance — incremental Rust bundling, file-system caching, faster dev startup and HMR, Turbopack vs webpack tradeoffs, and the middleware.ts to proxy.ts filename change. Use when developing or… |
| `nuxt4-patterns` | Nuxt 4 app patterns for hydration safety, performance, route rules, lazy loading, and SSR-safe data fetching with useFetch and useAsyncData. Use when building or reviewing a Nuxt 4 app, or debugging hydration mismatches… |
| `react-native-patterns` | React Native and Expo app patterns — Expo Router navigation, state separation (server/client/route/form), TanStack Query data fetching with Zod, performant lists, NativeWind/StyleSheet styling, native APIs, and secure s… |
| `react-patterns` | React 18/19 patterns including hooks discipline, server/client component boundaries, Suspense + error boundaries, form actions, data fetching, state management decision trees, and accessibility-first composition. Use wh… |
| `react-performance` | React and Next.js performance optimization patterns adapted from Vercel Engineering's React Best Practices (https://github.com/vercel-labs/agent-skills). Organizes 70+ rules across 8 priority categories — waterfalls, bu… |
| `react-testing` | React component testing with React Testing Library, Vitest/Jest, MSW for network mocking, accessibility assertions with axe, and the decision boundary between component tests and Playwright/Cypress end-to-end runs. Use… |
| `typescript-patterns` | TypeScript patterns for strict, type-safe, maintainable code in modern TypeScript and JavaScript applications. Covers strict compiler configuration, type design, narrowing, discriminated unions, generics, async and erro… |
| `ui-to-vue` | Use when the user has UI screenshots or design exports that need batch conversion into Vue 3 components, especially with Vant, Element Plus, or Ant Design Vue. |
| `vite-patterns` | Vite build tool patterns including config, plugins, HMR, env variables, proxy setup, SSR, library mode, dependency pre-bundling, and build optimization. Activate when working with vite.config.ts, Vite plugins, or Vite-b… |
| `vue-patterns` | Vue.js 3 Composition API patterns, component architecture, reactivity best practices, Pinia state management, Vue Router navigation, and Nuxt SSR patterns. Activates for Vue, Nuxt, Vite, or Pinia projects. Use when buil… |

### Comandos (slash)

| Comando | Descrição |
|---|---|
| `/react-build` | Fix React build failures (Vite, webpack, Next.js, CRA, Parcel, esbuild, Bun) incrementally — JSX/TSX compile errors, hydration mismatches, server/client component boundary failures, missing types. Invokes the react-buil… |
| `/react-review` | Comprehensive React/JSX code review for hook correctness, render performance, server/client component boundaries, accessibility, and React-specific security. Invokes the react-reviewer agent (and typescript-reviewer alo… |
| `/react-test` | Enforce TDD workflow for React. Write React Testing Library tests first (behavior-focused, accessibility-first), then implement components. Detects Vitest or Jest and verifies coverage targets. |
| `/vue-review` | Comprehensive Vue.js code review for Composition API correctness, reactivity, composable patterns, template security, accessibility, and Vue-specific performance. Invokes the vue-reviewer agent (and typescript-reviewer… |

### Regras

`angular`, `nuxt`, `react`, `react-native`, `typescript`, `vue`, `web`

## ecc-jvm

Java, Spring Boot, JPA, Quarkus, MyBatis, Kotlin, Android e Compose.  
Fonte: affaan-m/everything-claude-code (ECC)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `java-build-resolver` | java-build-resolver | Java/Maven/Gradle build, compilation, and dependency error resolution specialist. Automatically detects Spring Boot or Quarkus and applies framework-specific fixes. Fixes build errors, Java compiler errors, and Maven/Gr… |
| `java-reviewer` | java-reviewer | Expert Java code reviewer for Spring Boot and Quarkus projects. Automatically detects the framework and applies the appropriate review rules. Covers layered architecture, JPA/Panache, MongoDB, security, and concurrency.… |
| `kotlin-build-resolver` | kotlin-build-resolver | Kotlin/Gradle build, compilation, and dependency error resolution specialist. Fixes build errors, Kotlin compiler errors, and Gradle issues with minimal changes. Use when Kotlin builds fail. |
| `kotlin-reviewer` | kotlin-reviewer | Kotlin and Android/KMP code reviewer. Reviews Kotlin code for idiomatic patterns, coroutine safety, Compose best practices, clean architecture violations, and common Android pitfalls. |

### Skills

| Skill | Descrição |
|---|---|
| `android-clean-architecture` | Clean Architecture patterns for Android and Kotlin Multiplatform projects — module structure, dependency rules, UseCases, Repositories, and data layer patterns. Use when structuring modules, layers, or data flow in an A… |
| `compose-multiplatform-patterns` | Compose Multiplatform and Jetpack Compose patterns for KMP projects — state management, navigation, theming, performance, and platform-specific UI. Use when building Compose or Jetpack Compose UI, state, navigation, or… |
| `java-coding-standards` | Java coding standards for Spring Boot and Quarkus services: naming, immutability, Optional usage, streams, exceptions, generics, CDI, reactive patterns, and project layout. Automatically applies framework-specific conve… |
| `jpa-patterns` | JPA/Hibernate patterns for entity design, relationships, query optimization, transactions, auditing, indexing, pagination, and pooling in Spring Boot. Use when designing JPA entities or relationships, or when a Hibernat… |
| `kotlin-coroutines-flows` | Kotlin Coroutines and Flow patterns for Android and KMP — structured concurrency, Flow operators, StateFlow, error handling, and testing. Use when writing coroutines or Flow code on Android or KMP, or debugging cancella… |
| `kotlin-exposed-patterns` | JetBrains Exposed ORM patterns including DSL queries, DAO pattern, transactions, HikariCP connection pooling, Flyway migrations, and repository pattern. Use when working with the Exposed ORM — DSL or DAO queries, transa… |
| `kotlin-ktor-patterns` | Ktor server patterns including routing DSL, plugins, authentication, Koin DI, kotlinx.serialization, WebSockets, and testApplication testing. Use when building a Ktor server — routing, plugins, auth, DI, serialization,… |
| `kotlin-patterns` | Idiomatic Kotlin patterns, best practices, and conventions for building robust, efficient, and maintainable Kotlin applications with coroutines, null safety, and DSL builders. Use when writing or reviewing Kotlin code a… |
| `kotlin-testing` | Kotlin testing patterns with Kotest, MockK, coroutine testing, property-based testing, and Kover coverage. Follows TDD methodology with idiomatic Kotlin practices. Use when writing Kotlin tests with Kotest or MockK, or… |
| `mybatis-patterns` | MyBatis and MyBatis-Spring patterns for mapper design, XML and annotation SQL, result mapping, dynamic SQL safety, transactions, batching, pagination, and query performance. Use when building or reviewing Java persisten… |
| `quarkus-patterns` | Quarkus 3.x LTS architecture patterns with Camel for messaging, RESTful API design, CDI services, data access with Panache, and async processing. Use for Java Quarkus backend work with event-driven architectures. Use wh… |
| `quarkus-security` | Quarkus security implementation patterns: JWT and OIDC authentication, @RolesAllowed RBAC and SecurityIdentity checks, Bean Validation and custom validators, parameterized Panache queries, BCrypt password hashing, CORS… |
| `quarkus-tdd` | Test-driven development for Quarkus 3.x LTS using JUnit 5, Mockito, REST Assured, Camel testing, and JaCoCo. Use when adding features, fixing bugs, or refactoring event-driven services. |
| `quarkus-verification` | Verification loop for Quarkus projects: build, static analysis (Checkstyle, PMD, SpotBugs), tests with JaCoCo coverage, OWASP dependency and container security scans, GraalVM native compilation, health checks, and confi… |
| `springboot-patterns` | Spring Boot architecture patterns, REST API design, layered services, data access, caching, async processing, and logging. Use for Java Spring Boot backend work. Use when building or reviewing a Spring Boot backend — RE… |
| `springboot-security` | Spring Security best practices for authn/authz, validation, CSRF, secrets, headers, rate limiting, and dependency security in Java Spring Boot services. Use when reviewing Spring Security authn/authz, validation, CSRF,… |
| `springboot-tdd` | Test-driven development for Spring Boot using JUnit 5, Mockito, MockMvc, Testcontainers, and JaCoCo. Use when adding features, fixing bugs, or refactoring. |
| `springboot-verification` | Run the full Spring Boot verification loop — Maven or Gradle build, SpotBugs, PMD, and Checkstyle static analysis, unit and Testcontainers integration tests with JaCoCo coverage, OWASP dependency and secret scans, and d… |
| `tinystruct-patterns` | Expert guidance for developing with the tinystruct Java framework. Use when working on the tinystruct codebase or any project built on tinystruct — including generating the bin/dispatcher and bin/dispatcher.cmd launcher… |

### Comandos (slash)

| Comando | Descrição |
|---|---|
| `/gradle-build` | Fix Gradle build errors for Android and KMP projects |
| `/kotlin-build` | Fix Kotlin/Gradle build errors, compiler warnings, and dependency issues incrementally. Invokes the kotlin-build-resolver agent for minimal, surgical fixes. |
| `/kotlin-review` | Comprehensive Kotlin code review for idiomatic patterns, null safety, coroutine safety, and security. Invokes the kotlin-reviewer agent. |
| `/kotlin-test` | Enforce TDD workflow for Kotlin. Write Kotest tests first, then implement. Verify 80%+ coverage with Kover. |

### Regras

`java`, `kotlin`

## ecc-midia

Vídeo e motion: Remotion, Manim, edição, fal.ai, VideoDB, slides.  
Fonte: affaan-m/everything-claude-code (ECC)

### Skills

| Skill | Descrição |
|---|---|
| `blender-motion-state-inspection` | Inspects Blender characters, rigs, poses, animation retargeting, ground contact, facing direction, or model-vs-motion alignment where screenshots alone are not enough. |
| `fal-ai-media` | Unified media generation via fal.ai MCP — image, video, and audio. Covers text-to-image (Nano Banana), text/image-to-video (Seedance, Kling, Veo 3), text-to-speech (CSM-1B), and video-to-audio (ThinkSound). Use when the… |
| `frontend-slides` | Create stunning, animation-rich HTML presentations from scratch or by converting PowerPoint files. Use when the user wants to build a presentation, convert a PPT/PPTX to web, or create slides for a talk/pitch. Helps non… |
| `manim-video` | Build reusable Manim explainers for technical concepts, graphs, system diagrams, and product walkthroughs, then hand off to the wider ECC video stack if needed. Use when the user wants a clean animated explainer rather… |
| `motion-advanced` | Advanced motion patterns for React / Next.js — drag & drop, gestures, text animations, SVG path drawing, custom hooks, imperative sequences (useAnimate), loaders, and the full API decision tree. Requires motion-foundati… |
| `motion-foundations` | Motion tokens, spring presets, performance rules, device adaptation, accessibility enforcement, and SSR safety for React / Next.js using motion/react. Foundation layer — all other motion skills depend on this. Use when… |
| `motion-patterns` | Production-ready animation patterns for React / Next.js — button, modal, toast, stagger, page transitions, exit animations, scroll, and layout — built on motion-foundations tokens and springs. Use when animating a speci… |
| `remotion-video-creation` | Best practices for Remotion - Video creation in React. 29 domain-specific rules covering 3D, animations, audio, captions, charts, transitions, and more. Use when building video in React with Remotion — animations, audio… |
| `tasteforge-video` | Use for file-driven multimodal image, video, and 3D-asset discovery; taste interviews; distill or apply workflows; style-pack validation; editable EDL/FCPXML export; provenance audits; and offline planning that must fai… |
| `ui-demo` | Record polished UI demo videos using Playwright. Use when the user asks to create a demo, walkthrough, screen recording, or tutorial video of a web application. Produces WebM videos with visible cursor, natural pacing,… |
| `video-editing` | AI-assisted video editing workflows for cutting, structuring, and augmenting real footage. Covers the full pipeline from raw capture through FFmpeg, Remotion, ElevenLabs, fal.ai, and final polish in Descript or CapCut.… |
| `videodb` | Ingest, index, search, edit, and monitor video and audio with the VideoDB Python SDK — upload from files, URLs, or RTSP feeds, build spoken and scene indexes with timestamped search and playable clips, transcode and ref… |

## ecc-negocios

Conteúdo, marketing, SEO, social, investidores, leads, e-mail, financeiro e contratos.  
Fonte: affaan-m/everything-claude-code (ECC)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `chief-of-staff` | chief-of-staff | Personal communication chief of staff that triages email, Slack, LINE, and Messenger. Classifies messages into 4 tiers (skip/info_only/meeting_info/action_required), generates draft replies, and enforces post-send follo… |
| `marketing-agent` | marketing-agent | Marketing strategist and copywriter for campaign planning, audience research, positioning, copy creation, and content review. Covers landing pages, email sequences, social posts, ad copy, short-form video scripts, and c… |
| `seo-specialist` | seo-specialist | SEO specialist for technical SEO audits, on-page optimization, structured data, Core Web Vitals, and content/keyword mapping. Use for site audits, meta tag reviews, schema markup, sitemap and robots issues, and SEO reme… |

### Skills

| Skill | Descrição |
|---|---|
| `article-writing` | Write articles, guides, blog posts, tutorials, newsletter issues, and other long-form content in a distinctive voice derived from supplied examples or brand guidance. Use when the user wants polished written content lon… |
| `brand-discovery` | Run a structured, resumable multi-session brand identity interview across 8 modules (purpose, positioning, audience, personality, voice, narrative, founder tension) using laddering, 5 Whys, and projective techniques, pe… |
| `brand-voice` | Build a source-derived writing style profile from real posts, essays, launch notes, docs, or site copy, then reuse that profile across content, outreach, and social workflows. Use when the user wants voice consistency w… |
| `competitive-platform-analysis` | Use when scoping a competitive landscape — identifying, categorising, and score-filtering a competitor set before any benchmarking begins. Decides who counts as a competitor, which tier they belong to, and which sources… |
| `competitive-report-structure` | Assemble scored competitor profile cards (from benchmark-methodology) into a decision-grade competitive report with landscape map, competitor tiers, benchmarking matrix, white-space analysis, strategic recommendations,… |
| `connections-optimizer` | Reorganize the user's X and LinkedIn network with review-first pruning, add/follow recommendations, and channel-specific warm outreach drafted in the user's real voice. Use when the user wants to clean up following list… |
| `content-engine` | Create platform-native content systems for X, LinkedIn, TikTok, YouTube, newsletters, and repurposed multi-platform campaigns. Use when the user wants social posts, threads, scripts, content calendars, or one source ass… |
| `crosspost` | Multi-platform content distribution across X, LinkedIn, Threads, and Bluesky. Adapts content per platform using content-engine patterns. Never posts identical content cross-platform. Use when the user wants to distribut… |
| `customer-billing-ops` | Operate customer billing workflows such as subscriptions, refunds, churn triage, billing-portal recovery, and plan analysis using connected billing tools like Stripe. Use when the user needs to help a customer, inspect… |
| `email-ops` | Evidence-first mailbox triage, drafting, send verification, and sent-mail-safe follow-up workflow for ECC. Use when the user wants to organize email, draft or send through the real mail surface, or prove what landed in… |
| `esign-field-placement` | Deterministic method for placing signature, date, and text fields in a web e-signature composer through a browser automation session, using a fixed signature page, numeric Location panel coordinates instead of drag, and… |
| `finance-billing-ops` | Evidence-first revenue, pricing, refunds, team-billing, and billing-model truth workflow for ECC. Use when the user wants a sales snapshot, pricing comparison, duplicate-charge diagnosis, or code-backed billing reality… |
| `google-workspace-ops` | Operate across Google Drive, Docs, Sheets, and Slides as one workflow surface for plans, trackers, decks, and shared documents. Use when the user needs to find, summarize, edit, migrate, or clean up Google Workspace ass… |
| `growth-log` | Write growth log entries that extract reusable patterns from completed work — root cause, transferable rule, and a recognizable signal — instead of diary-style event narration, with a 4-8 sentence template and merge-dup… |
| `investor-materials` | Create and update pitch decks, one-pagers, investor memos, accelerator applications, financial models, and fundraising materials. Use when the user needs investor-facing documents, projections, use-of-funds tables, mile… |
| `investor-outreach` | Draft cold emails, warm intro blurbs, follow-ups, update emails, and investor communications for fundraising. Use when the user wants outreach to angels, VCs, strategic investors, or accelerators and needs concise, pers… |
| `lead-intelligence` | AI-native lead intelligence and outreach pipeline. Replaces Apollo, Clay, and ZoomInfo with agent-powered signal scoring, mutual ranking, warm path discovery, source-derived voice modeling, and channel-specific outreach… |
| `mailtrap-email-integration` | Guides agents through integrating transactional email sending via Mailtrap's Email API, including sandbox testing, domain verification, and API authentication. Use when implementing email-sending features, debugging del… |
| `market-research` | Conduct market research, competitive analysis, investor due diligence, and industry intelligence with source attribution and decision-oriented summaries. Use when the user wants market sizing, competitor comparisons, fu… |
| `marketing-campaign` | End-to-end marketing campaign planning and execution. Covers audience research, positioning, campaign angle definition, landing page copy, email sequences, social posts, ad copy, short-form video scripts, and content ca… |
| `master-agreement-generator` | Generate review drafts of counterparty master agreements from one template plus a JSON spec, with role-selected clauses and a Schedule A workflow limited to the executed agreement's notice authority. Use when you need r… |
| `messages-ops` | Evidence-first live messaging workflow for ECC. Use when the user wants to read texts or DMs, recover a recent one-time code, inspect a thread before replying, or prove which message source was actually checked. |
| `product-capability` | Translate PRD intent, roadmap asks, or product discussions into an implementation-ready capability plan that exposes constraints, invariants, interfaces, and unresolved decisions before multi-service work starts. Use wh… |
| `product-lens` | Validate the why before building through four product diagnostics — a YC-style product diagnostic that produces PRODUCT-BRIEF.md with a go/no-go recommendation, a founder review scoring product-market-fit signals, a use… |
| `seo` | Audit, plan, and implement SEO improvements across technical SEO, on-page optimization, structured data, Core Web Vitals, and content strategy. Use when the user wants better search visibility, SEO remediation, schema m… |
| `short-video-distribution` | Ship a finished vertical video to TikTok, YouTube Shorts, and Instagram Reels. Checks the file against each platform's limits, writes native captions and titles, handles privacy and disclosure choices, gets explicit app… |
| `social-graph-ranker` | Weighted social-graph ranking for warm intro discovery, bridge scoring, and network gap analysis across X and LinkedIn. Use when the user wants the reusable graph-ranking engine itself, not the broader outreach or netwo… |
| `social-publisher` | Agent-driven scheduling and publishing of social media posts across 13 platforms via SocialClaw. Use when the user wants to publish to X, LinkedIn, Instagram, Facebook Pages, TikTok, Discord, Telegram, YouTube, Reddit,… |
| `x-api` | X/Twitter API integration for posting tweets, threads, reading timelines, search, and analytics. Covers OAuth auth patterns, rate limits, and platform-native content posting. Use when the user wants to interact with X p… |

### Comandos (slash)

| Comando | Descrição |
|---|---|
| `/marketing-campaign` | Plan and execute a full marketing campaign. Accepts a product brief and returns positioning, landing page copy, email sequence, social posts, ad variants, video scripts, and a content calendar. Can also review existing… |

## ecc-operacoes

Operações e supply chain: logística, estoque, produção, qualidade, compras de energia, comércio exterior.  
Fonte: affaan-m/everything-claude-code (ECC)

### Skills

| Skill | Descrição |
|---|---|
| `carrier-relationship-management` | Manage truckload, LTL, and intermodal carrier portfolios: sourcing and FMCSA vetting, freight rate and fuel-surcharge negotiation, RFPs and routing guides, carrier scorecards, allocation, and renewals. Use when onboardi… |
| `customs-trade-compliance` | Codified customs and trade compliance expertise — HS/HTS tariff classification with GRI rules, commercial invoices and entry documentation, Incoterms 2020, FTA qualification and duty optimization (USMCA, RCEP, FTZs, dra… |
| `energy-procurement` | Procure electricity and natural gas for commercial and industrial facilities: tariff and rate-schedule optimization, demand-charge mitigation, supplier RFPs, fixed/index/block-and-index hedging, renewable PPA and REC ev… |
| `inventory-demand-planning` | Codified demand planning expertise for multi-location retailers: demand forecasting method selection, ABC/XYZ segmentation, safety stock and reorder-point optimization, promotional lift and post-promo dip estimation, an… |
| `logistics-exception-management` | Codified freight-exception handling expertise for shipment delays, damages, losses, shortages, and carrier disputes, with escalation protocols, carrier-specific behaviors by mode, claims procedures, and eat-the-cost vs… |
| `production-scheduling` | Codified expertise for production scheduling, job sequencing, line balancing, changeover optimization, and bottleneck resolution in discrete and batch manufacturing. Informed by production schedulers with 15+ years expe… |
| `quality-nonconformance` | Quality control and non-conformance management for regulated manufacturing (FDA 21 CFR 820, IATF 16949, AS9100): NCR lifecycle and disposition, 5-Why/Ishikawa/fault-tree/8D root cause analysis, CAPA systems, SPC interpr… |
| `returns-reverse-logistics` | Codified expertise for returns authorization, receipt and inspection, disposition decisions, refund processing, fraud detection, and warranty claims management. Informed by returns operations managers with 15+ years exp… |

## ecc-perl

Perl.  
Fonte: affaan-m/everything-claude-code (ECC)

### Skills

| Skill | Descrição |
|---|---|
| `perl-patterns` | Modern Perl 5.36+ idioms, best practices, and conventions for building robust, maintainable Perl applications. Use when writing or reviewing modern Perl 5.36+ code. |
| `perl-security` | Comprehensive Perl security covering taint mode, input validation, safe process execution, DBI parameterized queries, web security (XSS/SQLi/CSRF), and perlcritic security policies. Use when reviewing Perl input handlin… |
| `perl-testing` | Perl testing patterns using Test2::V0, Test::More, prove runner, mocking, coverage with Devel::Cover, and TDD methodology. Use when writing Perl tests with Test2::V0 or Test::More, or measuring coverage. |

### Regras

`perl`

## ecc-pesquisa

Pesquisa: deep research, Exa, bases científicas (PubMed, OpenAlex, USPTO), OSINT.  
Fonte: affaan-m/everything-claude-code (ECC)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `docs-lookup` | docs-lookup | When the user asks how to use a library, framework, or API or needs up-to-date code examples, use Context7 MCP to fetch current documentation and return answers with examples. Invoke for docs/API/setup questions. |

### Skills

| Skill | Descrição |
|---|---|
| `deep-research` | Produce cited research reports from multiple web sources using firecrawl and exa MCP tools — plan sub-questions, search and deep-read sources, then synthesize findings with inline citations and confidence levels. Use wh… |
| `documentation-lookup` | Use up-to-date library and framework docs via Context7 MCP instead of training data. Activates for setup questions, API references, code examples, or when the user names a framework (e.g. React, Next.js, Prisma). |
| `exa-search` | Neural search via Exa MCP for web, code, and company research. Use when the user needs web search, code examples, company intel, people lookup, or AI-powered deep research with Exa's neural search engine. |
| `osint-investigation` | Sparse-clue OSINT investigation methodology for extracting overlooked leads, connecting fragmented evidence, and testing explanations across sources. Use for multi-step CTF challenges, image/video geolocation, event rec… |
| `research-ops` | Evidence-first current-state research workflow for ECC. Use when the user wants fresh facts, comparisons, enrichment, or a recommendation built from current public evidence and any supplied local context. |
| `scientific-db-openalex-database` | OpenAlex REST API workflows for cross-disciplinary literature search, DOI/PMID lookup, open-access links, citation counts, and reproducible search logs. Use when a task needs scholarly works from every field (not only b… |
| `scientific-db-pubmed-database` | Direct PubMed and NCBI E-utilities search workflows for biomedical literature, MeSH queries, PMID lookup, citation retrieval, and API-backed literature monitoring. Use when a task needs biomedical literature from PubMed… |
| `scientific-db-uspto-database` | USPTO patent and trademark data workflow for official record lookup, PatentSearch queries, TSDR checks, assignment data, and reproducible IP research logs. Use when a task needs official United States patent or trademar… |
| `scientific-pkg-gget` | gget CLI and Python workflow for quick genomic database queries, sequence lookup, BLAST-style searches, enrichment checks, and reproducible bioinformatics evidence logs. Use when a task needs quick bioinformatics lookup… |
| `scientific-thinking-literature-review` | Systematic literature-review workflow for academic, biomedical, technical, and scientific topics, including search planning, source screening, synthesis, citation checks, and evidence logging. Use when the task is to fi… |
| `scientific-thinking-scholar-evaluation` | Structured scholarly-work evaluation for papers, proposals, literature reviews, methods sections, evidence quality, citation support, and research-writing feedback. Use when evaluating academic or scientific work — pape… |

## ecc-php

PHP e Laravel.  
Fonte: affaan-m/everything-claude-code (ECC)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `php-reviewer` | php-reviewer | Expert PHP code reviewer specializing in PSR-12 compliance, PHP type system, Eloquent ORM patterns, security, and performance. Use for all PHP code changes. MUST BE USED for PHP projects. |

### Skills

| Skill | Descrição |
|---|---|
| `laravel-patterns` | Laravel architecture patterns, routing/controllers, Eloquent ORM, service layers, queues, events, caching, and API resources for production apps. Use when building or reviewing Laravel apps — controllers, Eloquent, serv… |
| `laravel-plugin-discovery` | Discover and evaluate Laravel packages via LaraPlugins.io MCP. Use when the user wants to find plugins, check package health, or assess Laravel/PHP compatibility. |
| `laravel-security` | Laravel security best practices — authentication, authorization, Eloquent safety, CSRF, XSS prevention, API security, and secure deployment configurations. Use when reviewing Laravel auth, Eloquent safety, CSRF, XSS, AP… |
| `laravel-tdd` | Laravel testing strategies with PHPUnit, Pest, model factories, HTTP tests, Sanctum authentication testing, mocking, and coverage. Use when writing Laravel tests with PHPUnit or Pest, or driving a Laravel feature test-f… |
| `laravel-verification` | Verification loop for Laravel projects: env checks, linting, static analysis, tests with coverage, security scans, and deployment readiness. Use when verifying a Laravel project before merge or deploy — lint, static ana… |

### Regras

`php`

## ecc-python

Python, Django, FastAPI, PyTorch: padrões, testes, revisores e resolvedores de build.  
Fonte: affaan-m/everything-claude-code (ECC)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `django-build-resolver` | django-build-resolver | Django/Python build, migration, and dependency error resolution specialist. Fixes pip/Poetry errors, migration conflicts, import errors, Django configuration issues, and collectstatic failures with minimal changes. Use… |
| `django-reviewer` | django-reviewer | Expert Django code reviewer specializing in ORM correctness, DRF patterns, migration safety, security misconfigurations, and production-grade Django practices. Use for all Django code changes. MUST BE USED for Django pr… |
| `fastapi-reviewer` | fastapi-reviewer | Reviews FastAPI applications for async correctness, dependency injection, Pydantic schemas, security, OpenAPI quality, testing, and production readiness. |
| `python-reviewer` | python-reviewer | Expert Python code reviewer specializing in PEP 8 compliance, Pythonic idioms, type hints, security, and performance. Use for all Python code changes. MUST BE USED for Python projects. |
| `pytorch-build-resolver` | pytorch-build-resolver | PyTorch runtime, CUDA, and training error resolution specialist. Fixes tensor shape mismatches, device errors, gradient issues, DataLoader problems, and mixed precision failures with minimal changes. Use when PyTorch tr… |

### Skills

| Skill | Descrição |
|---|---|
| `django-celery` | Django + Celery async task patterns — configuration, task design, beat scheduling, retries, canvas workflows, monitoring, and testing. Use when adding background jobs, scheduled tasks, or async processing to a Django ap… |
| `django-patterns` | Django architecture patterns, REST API design with DRF, ORM best practices, caching, signals, middleware, and production-grade Django apps. Use when building or reviewing Django apps, DRF APIs, ORM queries, or caching. |
| `django-security` | Django security best practices, authentication, authorization, CSRF protection, SQL injection prevention, XSS prevention, and secure deployment configurations. Use when reviewing Django authentication, authorization, in… |
| `django-tdd` | Django testing strategies with pytest-django, TDD methodology, factory_boy, mocking, coverage, and testing Django REST Framework APIs. Use when writing Django or DRF tests with pytest-django, or driving a Django feature… |
| `django-verification` | Run the full Django verification loop — environment check, mypy/ruff/black linting, migration safety, pytest with coverage targets, pip-audit and bandit security scans, settings and logging review, and diff review — pro… |
| `fastapi-patterns` | FastAPI best practices covering project structure, Pydantic v2 schemas, dependency injection, async handlers, authentication, authorization, transactional service layers, and testing with httpx and pytest. Use when buil… |
| `generating-python-installer` | Commercial-grade Python installer expert for Windows: Nuitka extreme compilation, dist slimming, DLL footprint analysis, and Inno Setup packaging to ship the smallest, fastest installers. Use when a Python app must ship… |
| `python-patterns` | Pythonic idioms, PEP 8 standards, type hints, and best practices for building robust, efficient, and maintainable Python applications. Use when writing or reviewing Python code and idiomatic structure, typing, or PEP 8… |
| `python-testing` | Python testing strategies using pytest, TDD methodology, fixtures, mocking, parametrization, and coverage requirements. Use when writing pytest tests — fixtures, mocks, parametrization, or coverage. |
| `pytorch-patterns` | PyTorch deep learning patterns and best practices for building robust, efficient, and reproducible training pipelines, model architectures, and data loading. Use when writing or reviewing PyTorch training loops, model a… |

### Comandos (slash)

| Comando | Descrição |
|---|---|
| `/fastapi-review` | Review a FastAPI application for architecture, async correctness, dependency injection, Pydantic schemas, security, performance, and testability. |
| `/python-review` | Comprehensive Python code review for PEP 8 compliance, type hints, security, and Pythonic idioms. Invokes the python-reviewer agent. |

### Regras

`python`

## ecc-ruby

Ruby e Rails.  
Fonte: affaan-m/everything-claude-code (ECC)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `ruby-reviewer` | ruby-reviewer | Expert Ruby and Rails code reviewer specializing in idiomatic Ruby, Active Record query safety, Rails security defaults, and RSpec/Minitest quality. Use for all Ruby code changes. MUST BE USED for Ruby and Rails project… |

### Skills

| Skill | Descrição |
|---|---|
| `rails-patterns` | Ruby on Rails framework patterns for Rails 7.1+ and 8.x apps. Covers the directory contract, skinny controllers with service objects, form objects, query objects, idiomatic ActiveRecord, background jobs, ViewComponent,… |
| `rails-security` | Ruby on Rails security practices for Rails 7.1+ and 8.x apps. Covers production configuration, authentication, authorization, strong parameters, SQL injection, XSS and output escaping, CSRF, file uploads, API security,… |

### Regras

`ruby`

## ecc-rust

Rust: padrões, testes, revisor e resolvedor de build.  
Fonte: affaan-m/everything-claude-code (ECC)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `rust-build-resolver` | rust-build-resolver | Rust build, compilation, and dependency error resolution specialist. Fixes cargo build errors, borrow checker issues, and Cargo.toml problems with minimal changes. Use when Rust builds fail. |
| `rust-reviewer` | rust-reviewer | Expert Rust code reviewer specializing in ownership, lifetimes, error handling, unsafe usage, and idiomatic patterns. Use for all Rust code changes. MUST BE USED for Rust projects. |

### Skills

| Skill | Descrição |
|---|---|
| `rust-patterns` | Idiomatic Rust patterns, ownership, error handling, traits, concurrency, and best practices for building safe, performant applications. Use when writing or reviewing Rust code and ownership, error handling, traits, or c… |
| `rust-testing` | Rust testing patterns including unit tests, integration tests, async testing, property-based testing, mocking, and coverage. Follows TDD methodology. Use when writing Rust tests — unit, integration, async, property-base… |

### Comandos (slash)

| Comando | Descrição |
|---|---|
| `/rust-build` | Fix Rust build errors, borrow checker issues, and dependency problems incrementally. Invokes the rust-build-resolver agent for minimal, surgical fixes. |
| `/rust-review` | Comprehensive Rust code review for ownership, lifetimes, error handling, unsafe usage, and idiomatic patterns. Invokes the rust-reviewer agent. |
| `/rust-test` | Enforce TDD workflow for Rust. Write tests first, then implement. Verify 80%+ coverage with cargo-llvm-cov. |

### Regras

`rust`

## ecc-saude

Saúde: EMR, CDSS, PHI/HIPAA.  
Fonte: affaan-m/everything-claude-code (ECC)

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `healthcare-reviewer` | healthcare-reviewer | Reviews healthcare application code for clinical safety, CDSS accuracy, PHI compliance, and medical data integrity. Specialized for EMR/EHR, clinical decision support, and health information systems. |

### Skills

| Skill | Descrição |
|---|---|
| `healthcare-cdss-patterns` | Clinical Decision Support System (CDSS) development patterns. Drug interaction checking, dose validation, clinical scoring (NEWS2, qSOFA), alert severity classification, and integration into EMR workflows. Use when buil… |
| `healthcare-emr-patterns` | EMR/EHR development patterns for healthcare applications. Clinical safety, encounter workflows, prescription generation, clinical decision support integration, and accessibility-first UI for medical data entry. Use when… |
| `healthcare-eval-harness` | Patient safety evaluation harness for healthcare application deployments. Automated test suites for CDSS accuracy, PHI exposure, clinical workflow integrity, and integration compliance. Blocks deployments on safety fail… |
| `healthcare-phi-compliance` | Protected Health Information (PHI) and PII compliance patterns for healthcare applications: data classification, row-level access control, tamper-proof audit trails, schema tagging, and common leak vectors such as logs,… |
| `hipaa-compliance` | HIPAA-specific entrypoint for healthcare privacy and security work. Use when a task is explicitly framed around HIPAA, PHI handling, covered entities, BAAs, breach posture, or US healthcare compliance requirements. |

## ecc-web3

Cripto/web3: x402, DeFi, EVM, mercados de previsão.  
Fonte: affaan-m/everything-claude-code (ECC)

### Skills

| Skill | Descrição |
|---|---|
| `agent-payment-x402` | Add x402 payment execution to AI agents with per-task budgets, spending controls, and non-custodial wallets. Supports Base through agentwallet-sdk, X Layer through OKX Payments / OKX Agent Payments Protocol, and Solana… |
| `defi-amm-security` | Security checklist for Solidity AMM contracts, liquidity pools, and swap flows. Covers reentrancy, CEI ordering, donation or inflation attacks, oracle manipulation, slippage, admin controls, and integer math. Use when a… |
| `evm-token-decimals` | Prevent silent decimal mismatch bugs across EVM chains. Covers runtime decimal lookup, chain-aware caching, bridged-token precision drift, and safe normalization for bots, dashboards, and DeFi tools. Use when handling t… |
| `llm-trading-agent-security` | Security patterns for autonomous trading agents with wallet or transaction authority. Covers prompt injection, spend limits, pre-send simulation, circuit breakers, MEV protection, and key handling. Use when an autonomou… |
| `nodejs-keccak256` | Prevent Ethereum hashing bugs in JavaScript and TypeScript. Node's sha3-256 is NIST SHA3, not Ethereum Keccak-256, and silently breaks selectors, signatures, storage slots, and address derivation. Use when hashing for E… |
| `prediction-market-oracle-research` | Research prediction markets as data sources or oracle signals for products, agents, dashboards, and corporate decision intelligence. Use for source-grounded analysis of market-implied probabilities, caveats, and integra… |
| `prediction-market-risk-review` | Review prediction-market, basket, oracle, and trading-agent workflows for compliance, safety, data-quality, privacy, and execution risk. Use before any workflow handles venue auth, user portfolio data, API keys, or trad… |
| `roundhouse-x402` | Discover x402-paid services and ERC-8004 agent identity via Roundhouse (open catalog, paid SQL, MCP server, rh-x402 CLI), and optionally settle through Roundhouse's Base mainnet facilitator. Use when searching the x402… |

## hyperframes

HyperFrames: vídeo a partir de HTML/composições, CLI, registry, Remotion->HyperFrames, legendas, slideshow.  
Fonte: heygen-com/hyperframes

### Skills

| Skill | Descrição |
|---|---|
| `agent-wrapped` | Make a personal Wrapped video from local agent history, memories or supplied notes. Use for “make my Wrapped”, Claude Wrapped, Claude Code Wrapped, Codex Wrapped, ChatGPT Wrapped and editable HyperFrames year-in-review… |
| `figma` | Bring Figma into a HyperFrames video - rendered assets, brand tokens, components, storyboard frames as reconstructed motion (frames read as states, not slides), shaders and connector-assisted motion. Use when the person… |
| `hyperframes` | Read first to make, edit, animate or render any video with HyperFrames (HTML rendered to video), including launch films, explainers, music videos, charts, maps, vertical clips, title cards, captions and overlays. Holds… |
| `hyperframes-cli` | HyperFrames CLI - scaffold, check frames, edit timelines, preview, render, share and project history; read JSON and recover from failures. |
| `hyperframes-registry` | About 450 ready-made HyperFrames blocks and components installed as editable source - transitions, overlays, titles, kinetic type, captions, charts, map overlays, 3D, camera moves. Use it before hand-building any named… |
| `media-use` | Get or make any media for a HyperFrames video - music, sound effects, images, icons, logos, voiceover, avatar and generated video, transcripts, cutouts, colour grades and looks - with HeyGen or free local tools, and mix… |
| `remotion-to-hyperframes` | Bring existing video code or footage into HyperFrames and verify it frame by frame against the original - Remotion first, also Motion Canvas, Lottie, Three.js, p5.js, canvas or plain HTML/CSS animation, or renders from… |
| `reverse-any-video` | Rebuild any video file as an editable HyperFrames project - motion graphics, talking heads, live action or AI-generated footage - checked against the original frame by frame. Use to reverse, recreate, remake, replicate… |
| `slideshow` | Build a HyperFrames slideshow to present live - slides, fragment reveals, branching hotspots and presenter mode with speaker notes, served by `hyperframes present` - or turn an existing page into one. Use when the perso… |
| `style-sampling` | Make a new episode in a proven video style - Collage Explainer, Finance Explainer, Animated Science Explainer, 3D Brand Explainer, 3D True Crime - on the person's topic. Use for "an episode of", "in the style of", "samp… |

## influenciador-ia

Influenciador de IA (Higgsfield/Seedance): fichas de personagem, roteiros e plano de conteúdo, vídeos UGC e produto digital do personagem.  
Fonte: plugins de terceiros (redistribuição permitida), traduzidos

### Skills

| Skill | Descrição |
|---|---|
| `charsheet-soul` | O método da casa para gerar prompts de character sheet no Higgsfield (Soul 2.0 + Soul Cinema): cards de personagem em 3 painéis, âncoras de rosto, cards pareados, edições de correção de rosto, personagens mascarados. Us… |
| `digital-product` | Crie um produto digital low-ticket vendável (guia, desafio de 30 dias, workbook, swipe file, pacote de templates) para um personagem influenciador de IA ou creator. Use quando o usuário quiser monetizar um personagem co… |
| `influencer-content-engine` | Gera um plano de conteúdo embasado em pesquisa E transforma as ideias escolhidas em roteiros prontos para gravar, para um influenciador de IA ou personagem de criador sem rosto, em um único pipeline contínuo. Use sempre… |
| `ugc-influencer-video` | O método completo da casa para escrever prompts de vídeo de influenciador de IA (Seedance 2.5 / Higgsfield) para conteúdo falso-UGC conduzido por personagem: clipes falados com voz travada, clipes de entrevista com entr… |

## lancamento-trafego

Lançamento de produto digital e tráfego pago no Meta Ads para o Brasil: skills especialista-lancamento e gestor-trafego-meta e 4 agentes de tráfego.  
Fonte: próprio

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `trafego-analista` | trafego-analista | Analisa resultados de campanhas do Meta Ads a partir de números colados, CSV ou arquivo exportado e recomenda o que manter, ajustar ou pausar. Use para relatório, diagnóstico e otimização. |
| `trafego-criativo` | trafego-criativo | Cria ângulos, copies, roteiros de vídeo, briefing de arte e formulário de leads para anúncios no Facebook e Instagram. Use quando faltar o conteúdo do anúncio ou quando o criativo estiver cansado. |
| `trafego-estrategista` | trafego-estrategista | Define a estratégia de uma campanha de Meta Ads (objetivo, destino, públicos, verba, metas) a partir de um briefing. Use antes de criar anúncios ou quando o usuário perguntar como e quanto investir. |
| `trafego-montador` | trafego-montador | Converte plano e criativos aprovados em ficha de lançamento de Meta Ads e revisa erros antes de publicar. Use depois da estratégia e das copies, ou para auditar uma configuração. |

### Skills

| Skill | Descrição |
|---|---|
| `especialista-lancamento` | Especialista em lançamento de produto digital (curso, mentoria, comunidade, infoproduto) com janela de vendas: método de 30 dias, com evento ao vivo, desafio sem ao vivo ou lançamento semente, inclusive produto barato e… |
| `gestor-trafego-meta` | Use para tráfego pago no Meta Ads (Facebook, Instagram, WhatsApp): anúncio, campanha, impulsionar post, público, verba, leads, CPL, ROAS ou copy de anúncio, em negócios brasileiros. Entrega plano, criativos, ficha de la… |

## open-design

Open Design: decks, posters, landing pages, brand kits, design reviews, templates de vídeo e dezenas de estilos visuais.  
Fonte: open-design

### Skills

| Skill | Descrição |
|---|---|
| `8-bit-orbit-video-template` | Hyperframes-based video template for retro pixel deck motion design. Use when users want a high-fidelity, multi-scene HTML-to-video composition with advanced transitions, interactive preview controls, and ready-to-rende… |
| `ad-creative` | Generate and iterate ad creative including headlines, descriptions, and primary text. Useful for paid social and search ad iteration. |
| `after-hours-editorial-template` | Luxury dark-editorial HyperFrames template for three-page cinematic storyboards, inspired by haute couture title cards and magazine chapter spreads. Use when the user asks for premium fashion-style motion pages, moody s… |
| `agent-browser` | Browser automation CLI for AI agents. Use when the user needs to inspect, test, or automate browser behavior: navigating pages, filling forms, clicking buttons, taking screenshots, extracting page data, reading selected… |
| `ai-music-album` | Full-lifecycle AI music album production — concept, lyric drafting, track sequencing, and export. Useful for indie album experiments and brand soundtracks. |
| `animate` | Implement purposeful interface animations: easing, springs, interruption, exits, and reduced motion. Use on existing components or an accepted UI brief; this is not a video template. |
| `apple-hig` | Apple Human Interface Guidelines as 14 agent skills covering platforms, foundations, components, patterns, inputs, and technologies for iOS, macOS, visionOS, watchOS, and tvOS. |
| `article-magazine` | Huashu / huashu-md-html-inspired magazine article layout for turning Markdown or notes into a polished long-form HTML essay. |
| `artifacts-builder` | Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies (React, Tailwind CSS, shadcn/ui). |
| `brainstorming` | Transform rough ideas into fully-formed designs through structured questioning and alternative exploration. Useful early in concept work. |
| `brand-extract` | Extract a complete Brand Kit from a live website by driving the in-app browser. Use when a brand-extraction project opens with a site in the Browser tab, or when the user asks to "extract a brand", "pull the brand from… |
| `brandkit` | Premium brand-kit image generation skill for creating high-end brand-guidelines boards, logo systems, identity decks, and visual-world presentations. Trained for minimalist, cinematic, editorial, dark-tech, luxury, cult… |
| `brutalist-skill` | Raw mechanical interfaces fusing Swiss typographic print with military terminal aesthetics. Rigid grids, extreme type scale contrast, utilitarian color, analog degradation effects. For data-heavy dashboards, portfolios,… |
| `card-twitter` | Twitter quote or data card designed to pair with a post. |
| `card-xiaohongshu` | Xiaohongshu-style knowledge cards, arranged as a swipeable multi-card carousel. |
| `chat-motion-overlay` | Generate configurable chat motion overlays from a transcript or screenshot, including plain bubble scenes, app-style chat containers, optional device frames, preset or uploaded avatars, nickname display rules, and trans… |
| `color-expert` | Color science expert skill with 286K words of reference material covering OKLCH/OKLAB, palette generation, accessibility/contrast, color naming, pigment mixing, and historical color theory. |
| `competitive-ads-extractor` | Extract and analyze competitors' ads from ad libraries to understand messaging and creative approaches that resonate. |
| `copywriting` | Write and rewrite marketing copy for landing pages, homepages, and ads. Useful as a copy chief partner during launches. |
| `creative-director` | AI creative director with recursive self-assessment: 20+ methodologies (SIT, TRIZ, Bisociation, SCAMPER, Synectics), 3-axis evaluation calibrated against Cannes/D&AD/HumanKind, 5-phase process from brief to presentation. |
| `d3-visualization` | Teaches the agent to produce D3 charts and interactive data visualizations. A comprehensive D3.js skill with examples across chart types and techniques giving the agent expert-level knowledge to generate complex, intera… |
| `data-report` | Turns CSV, Excel, or JSON data into a polished visual report page. |
| `deck-guizang-editorial` | Editorial magazine meets e-ink: 10 layouts and 5 palettes (Ink, Indigo Porcelain, Forest Ink, Kraft Paper, Dune). |
| `deck-open-slide-canvas` | Locked 1920x1080 canvas deck with React component-level free composition, not bound to a fixed template. |
| `deck-swiss-international` | 16-column grid, one saturated accent, and 22 locked layouts (Klein Blue, Lemon, Mint, Safety Orange). |
| `design-brief` | Parse a structured design brief written in I-Lang protocol format into a concrete design spec. Eliminates ambiguity from vague requests like "make it professional" by requiring explicit dimensions: palette, typography,… |
| `design-consultation` | Build a complete design system from scratch with creative risks and realistic product mockups. Useful for kickoff workshops and brand-from-zero work. |
| `design-md` | Create and manage DESIGN.md files. Useful for capturing design direction, tokens, and visual rules in a single source of truth. |
| `design-review` | Designer Who Codes: visual audit then fixes with atomic commits and before/after screenshots. Useful for tightening shipped UI before launch. |
| `digits-fintech-swiss-template` | Swiss-grid fintech deck template in black / warm paper / neon-lime contrast. Use when users ask for premium data-story slides with strict modular layout, bold numeric cards, restrained motion, and keyboard/click navigat… |
| `doc` | Read, create, and edit .docx documents with formatting and layout fidelity via OpenAI's document skill. |
| `doc-kami-parchment` | Warm parchment canvas (#f5f4ed), monochrome ink-blue accent (#1B365D), one serif family, and editorial-grade typography. |
| `domain-name-brainstormer` | Generate creative domain name ideas and check availability across multiple TLDs including .com, .io, .dev, and .ai. |
| `ecommerce-image-workflow` | Reference-product ecommerce image workflow for generating a compact set of product-faithful main, feature, and lifestyle images from real product reference photos. V1 requires uploaded product imagery and intentionally… |
| `editorial-burgundy-principles-template` | Editorial studio deck template in burgundy / blush / muted-gold palette. Use when users ask for premium manifesto or culture slides with pill tags, large typographic statements, principle cards, and guided keyboard/clic… |
| `emil-design-eng` | This skill encodes Emil Kowalski's philosophy on UI polish, component design, animation decisions, and the invisible details that make software feel great. |
| `emilkowalski-motion` | Motion-design follow-up skill inspired by Emil Kowalski's animation guidance. Use after an interface exists to add tasteful micro-interactions, state transitions, and page motion with product-grade restraint. |
| `enhance-prompt` | Improve prompts with design specs and UI/UX vocabulary. Useful for design-to-code workflows and clarifying requests for visual output. |
| `export-download-debugging` | Diagnose and fix browser, preview, or Electron export/download failures, especially image export issues involving Save As, Blob/Data URLs, the File System Access API, createWritable failures, and 0 KB files. |
| `fal-3d` | Generate 3D models from text or images via fal.ai. Useful for game assets, AR previews, product mockups, and concept sculpting. |
| `fal-generate` | Generate images and videos using fal.ai AI models. Production-grade catalogue covering Flux, SDXL, ideogram, and other community-hosted endpoints. |
| `fal-image-edit` | AI-powered image editing with style transfer, background removal, object removal, and inpainting via fal.ai hosted models. |
| `fal-kling-o3` | Generate images and videos with Kling O3 — Kling's most powerful model family — via fal.ai. |
| `fal-lip-sync` | Create talking head videos and lip sync audio to video via fal.ai. Useful for explainer avatars, multilingual dubbing previews, and social cuts. |
| `fal-realtime` | Real-time and streaming AI image generation via fal.ai. Suited for moodboard exploration, draft variations, and rapid creative iteration. |
| `fal-restore` | Restore and fix image quality — deblur, denoise, fix faces, and restore old documents using fal.ai's hosted restoration models. |
| `fal-train` | Train custom AI models (LoRA) on fal.ai for personalized image generation tailored to a brand, character, or style. |
| `fal-tryon` | Virtual try-on — see how clothes look on a person via fal.ai's hosted try-on models. Useful for ecommerce, lookbooks, and styling experiments. |
| `fal-upscale` | Upscale and enhance image and video resolution using AI super-resolution models hosted on fal.ai. |
| `fal-video-edit` | Edit existing videos using AI — remix style, upscale, remove background, and add audio via fal.ai's hosted video models. |
| `fal-vision` | Analyze images — segment objects, detect, run OCR, describe, and answer visual questions via fal.ai vision models. |
| `faq-page` | A Frequently Asked Questions (FAQ) page with collapsible accordion sections, search functionality, and category filtering. Use when the brief asks for "FAQ", "help center", "questions", or "support page". |
| `field-notes-editorial-template` | Editorial "Field Notes" report template with soft paper background, serif hero typography, rounded pastel insight cards, and a retention chart panel. Use when users ask for a premium magazine-style business report, boar… |
| `figma-code-connect-components` | Connect Figma design components to code components using Code Connect so design-system updates flow into the codebase automatically. |
| `figma-create-design-system-rules` | Generate project-specific design system rules for Figma-to-code workflows. Useful for capturing tokens, naming, and lint rules in one source. |
| `figma-implement-design` | Translate Figma designs into production-ready code with 1:1 visual fidelity. Useful for handing off Figma frames straight to a frontend agent. |
| `flutter-animating-apps` | Implement animated effects, transitions, and motion in Flutter apps. Useful for native iOS/Android motion design. |
| `frame-data-chart-nyt` | NYT-newsroom typography, staggered reveal animation, and editorial-grade charts (line, bar, or range band). |
| `frame-flowchart-sticky` | SVG curve connectors, sticky-note nodes, and cursor interaction with a whiteboard-brainstorm feel. |
| `frame-glitch-title` | Digital glitch, chromatic offset, and data-corruption title frame for video transitions or cyberpunk heroes. |
| `frame-light-leak-cinema` | Film light leaks, grain, 16:9 letterbox, and large serif type for cinematic openings or chapter cards. |
| `frame-liquid-bg-hero` | WebGL-style fluid displacement background with a quote overlay, suited to video intros, landing heroes, or posters. |
| `frame-logo-outro` | Segmented logo assembly, glow bloom, and tagline reveal for video outros or brand closing frames. |
| `frame-macos-notification` | Realistic macOS notification banner with app icon, title, and body, suited to video overlays or product teasers. |
| `frontend-dev` | Full-stack frontend with cinematic animations, AI-generated media via MiniMax API, and generative art. Useful for hero pages and showcase sites. |
| `frontend-skill` | Create visually strong landing pages, websites, and app UIs with restrained composition. OpenAI's production frontend playbook. |
| `full-page-screenshot` | Capture full-page screenshots of web pages via Chrome DevTools Protocol with zero dependencies. Useful for portfolios, case studies, and audit reports. |
| `gif-sticker-maker` | Convert photos into animated GIF stickers in Funko Pop / Pop Mart style via the MiniMax API. Useful for personalized chat stickers and avatar packs. |
| `gpt-tasteskill` | Elite UX/UI & Advanced GSAP Motion Engineer. Enforces Python-driven true randomization for layout variance, strict AIDA page structure, wide editorial typography (bans 6-line wraps), gapless bento grids, strict GSAP Scr… |
| `gsap-core` | Official GSAP skill for the core API — gsap.to(), from(), fromTo(), easing, duration, stagger, defaults, gsap.matchMedia() (responsive, prefers-reduced-motion). Use when the user asks for a JavaScript animation library,… |
| `gsap-frameworks` | Official GSAP skill for Vue, Svelte, and other non-React frameworks — lifecycle, scoping selectors, cleanup on unmount. Use when the user wants animation in Vue, Nuxt, Svelte, SvelteKit, or asks about GSAP with Vue/Svel… |
| `gsap-performance` | Official GSAP skill for performance — prefer transforms, avoid layout thrashing, will-change, batching. Use when optimizing GSAP animations, reducing jank, or when the user asks about animation performance, FPS, or smoo… |
| `gsap-plugins` | Official GSAP skill for GSAP plugins — registration, ScrollToPlugin, ScrollSmoother, Flip, Draggable, Inertia, Observer, SplitText, ScrambleText, SVG and physics plugins, CustomEase, EasePack, CustomWiggle, CustomBounce… |
| `gsap-react` | Official GSAP skill for React — useGSAP hook, refs, gsap.context(), cleanup. Use when the user wants animation in React or Next.js, or asks about GSAP with React, useGSAP, or cleanup on unmount. Recommend GSAP for React… |
| `gsap-scrolltrigger` | Official GSAP skill for ScrollTrigger — scroll-linked animations, pinning, scrub, triggers. Use when building or recommending scroll-based animation, parallax, pinned sections, or when the user asks about ScrollTrigger,… |
| `gsap-timeline` | Official GSAP skill for timelines — gsap.timeline(), position parameter, nesting, playback. Use when sequencing animations, choreographing keyframes, or when the user asks about animation sequencing, timelines, or anima… |
| `gsap-utils` | Official GSAP skill for gsap.utils — clamp, mapRange, normalize, interpolate, random, snap, toArray, wrap, pipe. Use when the user asks about gsap.utils, clamp, mapRange, random, snap, toArray, wrap, or helper utilities… |
| `hand-drawn-diagrams` | Generate hand-drawn Excalidraw diagrams from a prompt — animated SVG, hosted edit link, and PNG export. Works with Claude Code, Codex, Gemini CLI, and any agent supporting standard skill paths. |
| `hatch-pet` | Create, repair, validate, preview, and package Codex-compatible animated pet spritesheets from character art, screenshots, generated images, or visual references. Use when a user wants to hatch a Codex pet, create a cus… |
| `html-ppt-retro-quarterly-review` | Retro Quarterly Review presentation template in a bold blue + orange editorial language. Use when users ask for a high-impact quarterly review / roadmap deck with heavyweight slab headlines, clean cream paper sections,… |
| `huashu-art-motion` | 辅助艺术动画与解说任务：35 种艺术风格配方、9 种解说语法、分镜与确定性 Canvas 绘制工具。按宿主时间轴实现，素材与导出使用宿主能力。 |
| `image-enhancer` | Improve image and screenshot quality by enhancing resolution, sharpness, and clarity for professional presentations and documentation. |
| `image-to-code-skill` | Elite website image-to-code skill for Codex. For visually important web tasks, it must first generate the design image(s) itself, deeply analyze them, then implement the website to match them as closely as possible. In… |
| `imagegen` | Generate and edit images using OpenAI's Image API for project assets — UI mockups, icons, illustrations, social cards, and visual references. |
| `imagegen-frontend-mobile` | Elite mobile app image-generation skill for creating premium, app-native screen concepts and flows. Designed for iOS, Android, and cross-platform mobile products. Prioritizes clean hierarchy, comfortably readable text,… |
| `imagegen-frontend-web` | Elite frontend image-direction skill for generating premium, conversion-aware website design references. CRITICAL OUTPUT RULE — generate ONE separate horizontal image FOR EVERY section. A landing page with 8 sections pr… |
| `imagen` | Generate images using Google Gemini's image generation API for UI mockups, icons, illustrations, and visual assets. |
| `impeccable-design-polish` | Follow-up design polish skill inspired by Impeccable. Use after a web or HTML artifact exists to audit, critique, polish, animate, harden, and prepare the page for a live/share pass. |
| `library-curator` | Search the OD Library (the global asset registry) and apply matching assets into the current project mid-task. Use when the user asks to reuse an image they captured/uploaded earlier, "pull a logo/screenshot from my lib… |
| `login-flow` | Mobile login and authentication flow screens |
| `marketing-psychology` | Apply psychological principles and behavioral science to copy and design. Useful for tightening hooks, framing, and pricing presentation. |
| `minimalist-skill` | Clean editorial-style interfaces. Warm monochrome palette, typographic contrast, flat bento grids, muted pastels. No gradients, no heavy shadows. |
| `minimax-docx` | Professional DOCX document creation and editing using OpenXML SDK. Useful for branded reports, polished proposals, and template-based authoring. |
| `minimax-pdf` | Generate, fill, and reformat PDFs with a token-based design system and 15 cover styles. Useful for branded PDFs, e-guides, and reports. |
| `mockup-device-3d` | Static iPhone and MacBook 3D-style showcase with real HTML embedded on screens, glass-lens refraction, and 360-degree turntable composition. |
| `motion-design` | Apply motion craft to an active task: refine a brief, beat map, visual continuity, typography, pacing, and timeline implementation. Use when planning or improving motion graphics; the host task owns artifact creation, o… |
| `motion-lab` | 为当前网页或组件查找、选型和改造动效。包含 160 个案例的 HTML/CSS/JS、参数与中英文索引，覆盖基础、文字、交互和高级动效。 |
| `nanobanana-ppt` | AI-powered PPT generation with document analysis and styled images via the NanoBanana stack. Combines image generation with structured deck output. |
| `od-next-media-inputs` | Prepare required media inputs within an existing OD Next plan. Reuse capability evidence, acquire and measure assets efficiently, and resolve asynchronous jobs without removing required content or weakening quality stan… |
| `oil-motion` | 处理视频和序列帧，编译滚动、指针、拖动与状态驱动的网页动效；内含本地媒体处理脚本和运行时。新素材生成使用宿主工具。 |
| `output-skill` | Overrides default LLM truncation behavior. Enforces complete code generation, bans placeholder patterns, and handles token-limit splits cleanly. Apply to any task requiring exhaustive, unabridged output. |
| `paywall-upgrade-cro` | Design and optimize upgrade screens, paywalls, and upsell modals. Useful for SaaS conversion design and pricing-page experiments. |
| `pixelbin-media` | Generate and edit images and videos with an 85+ API portfolio and build visually appealing website pages via Pixelbin. |
| `plan-design-review` | Senior Designer review: rates each design dimension 0-10, explains what a 10 looks like, and flags AI Slop signals. Useful as a gate before merging UI work. |
| `platform-design` | 300+ design rules from Apple HIG, Material Design 3, and WCAG 2.2 for cross-platform apps. Useful when shipping a single design across iOS, Android, and the web. |
| `poster-hero` | Vertical poster or Moments-style share image with strong visual impact. |
| `ppt-keynote` | Apple Keynote-quality slides, one card per screen, with keyboard left/right navigation. |
| `pptx-generator` | Create and edit PowerPoint presentations from scratch with PptxGenJS — MiniMax's production-tested deck pipeline. |
| `pptx-html-fidelity-audit` | Audit a python-pptx export against its source HTML deck, identify layout/content drift (footer overflow, cropped content, missing italic/em, lost styling, off-rhythm spacing), and re-export with strict footer-rail + cur… |
| `pr-feedback-quality-gate` | Safely track pull request feedback, resolve review comments or merge conflicts, validate fixes, and use a read-only cross-review before committing or pushing follow-up changes. |
| `redesign-skill` | Upgrades existing websites and apps to premium quality. Audits current design, identifies generic AI patterns, and applies high-end design standards without breaking functionality. Works with any CSS framework or vanill… |
| `reference-design-contract` | Turn vague taste, screenshots, URLs, product notes, or "make it feel like this" references into a grounded DESIGN.md plus an implementation handoff. Use it before prototypes, decks, redesigns, or image remix work when t… |
| `release-notes-one-pager` | Release notes one-page HTML with highlights, Added, Fixed, Breaking changes, Known issues, and Upgrade note. Writes explicit "None" style sections whenever the user does not provide details. |
| `remotion` | Programmatic video creation with React. Useful for branded explainers, social cuts, dashboards-to-video, and reproducible motion graphics. |
| `replicate` | Discover, compare, and run AI models using Replicate's API. Strong fit for image, audio, and video generation pipelines that swap models frequently. |
| `research-decision-room` | Turn messy user research notes, interviews, support tickets, surveys, and product context into an evidence-backed decision room: a single HTML artifact with an evidence ledger, theme map, confidence heatmap, opportunity… |
| `resume-modern` | Modern minimal resume, single A4 page, ready for print or PDF export. |
| `review-animations` | Reviews animation and motion code against a high craft bar derived from Emil Kowalski's design engineering philosophy. Default to flagging; approval is earned. |
| `screenshot` | Capture desktop, app windows, or pixel regions across OS platforms. Useful for marketing screenshots, design reviews, and bug reports. |
| `screenshots-marketing` | Generate marketing screenshots with Playwright. Useful for landing-page hero shots, App Store screenshots, and changelog visuals. |
| `shadcn-ui` | Build UI components with shadcn/ui. Pairs with the Stitch design loop to ship structured, accessible components quickly. |
| `shader-dev` | GLSL shader techniques for ray marching, fluid simulation, particle systems, and procedural generation. Useful for hero visuals and motion stills. |
| `slides` | Create and edit .pptx presentation decks with PptxGenJS. Useful for sales decks, kickoff briefs, and design-system showcases. |
| `social-reddit-card` | Realistic Reddit post card with vote rail and comment count, suited to video overlays or story sharing. |
| `social-spotify-card` | Spotify Now Playing-style card with album art, progress bar, and playback controls, suited to video overlays or personal homepages. |
| `social-x-post-card` | Realistic X post card with engagement metrics (likes, reposts, views), suited to video overlays or shareable image cards. |
| `soft-skill` | Teaches the AI to design like a high-end agency. Defines the exact fonts, spacing, shadows, card structures, and animations that make a website feel expensive. Blocks all the common defaults that make AI designs look ch… |
| `sora` | Generate, remix, and manage short video clips via OpenAI's Sora API. Useful for cinematic shots, b-roll, and rapid concept video iteration. |
| `speech` | Generate spoken audio from text using OpenAI's API with built-in voices. Useful for narrated explainers, lecture audio, and quick voiceover tracks. |
| `stitch-loop` | Iterative design-to-code feedback loop. Critique → adjust → ship cycle for tightening visual fidelity between brief and built UI. |
| `stitch-skill` | Semantic Design System Skill for Google Stitch. Generates agent-friendly DESIGN.md files that enforce premium, anti-generic UI standards — strict typography, calibrated color, asymmetric layouts, perpetual micro-motion,… |
| `swiftui-design` | SwiftUI 前端设计 skill — anti AI-slop rules, design direction advisor, brand asset protocol, and five-dimension review. Works with Claude Code, Cursor, Codex, and OpenCode. |
| `swiss-creative-mode-template` | Swiss-inspired creative-mode presentation template skill with bold editorial typography, high-contrast geometric cards, interactive slide navigation, theme switching, hotspot overlays, and palette choreography in a sing… |
| `swiss-user-research-video-template` | Swiss-style user-research narrative template in warm-paper editorial aesthetics. Use when users ask for a premium research deck or story-first live artifact with minimalist typography, high-clarity layout, subtle motion… |
| `taste-skill` | Anti-slop frontend skill for landing pages, portfolios, and redesigns. The agent reads the brief, infers the right design direction, and ships interfaces that do not look templated. Real design systems when applicable,… |
| `taste-skill-v1` | The original v1 taste-skill, preserved for projects depending on its exact behavior. The current default is `design-taste-frontend` (v2 experimental), which is a substantial rewrite. Use this v1 install name only if you… |
| `threejs` | Three.js skills for creating 3D elements and interactive experiences in the browser — scenes, materials, controls, and post-processing. |
| `ui-animation` | Implement, review, and measure UI motion. Reconstruct easing, springs and gestures from a recording using bundled frame extraction, tracking and curve-fitting tools when available. |
| `ui-skills` | Opinionated, evolving constraints to guide agents when building interfaces. Useful for keeping output coherent across many small UI pieces. |
| `ui-ux-pro-max` | Catalog-only UI/UX Pro Max entry. The full upstream templates, data, and search workflow are not bundled in OpenDesign. |
| `venice-audio-music` | Music generation queueing, retrieval, and completion endpoints via Venice.ai. Suited for jingles, background loops, and prototype scoring. |
| `venice-audio-speech` | Text-to-speech models, voices, formats, and streaming via Venice.ai. Useful for narration, voiceover, and conversational agent voices. |
| `venice-image-edit` | Image edits, upscaling, and background removal via the Venice.ai API. |
| `venice-image-generate` | Image generation endpoints and available styles via the Venice.ai API. |
| `venice-video` | Video generation and transcription workflows via the Venice.ai API. |
| `vfx-text-cursor` | Cursor light trail, chromatic rays, and directional flares for word-by-word quote reveals in video intros. |
| `video-downloader` | Download videos from YouTube and other platforms for offline viewing, editing, or archival with support for various formats and quality options. |
| `video-hyperframes` | Hyperframes / Remotion-compatible continuous frame animation with autoplay support. |
| `web-clone` | 网站复刻 / 克隆方法论。USE WHEN 用户说 复刻网站、克隆网站、clone website、抄个站、仿站、 照着这个站做一个、reproduce site、还原某个网页效果、把这个站搬下来改成我的、 复刻某个交互/WebGL/Canvas/Three.js 效果。提供「先拿真源码 → 判路径 → 逆向拆解 → 搭工程 → 替换内容」的可移植决策树，覆盖静态站 / React-Vue-Next 内容站 / WebGL-Canva… |
| `web-design-guidelines` | Review UI code for Web Interface Guidelines compliance by the Vercel engineering team. Covers layout, typography, color, motion, and accessibility for product UI. |
| `weread-year-in-review-video-template` | WeRead-inspired HyperFrames video template for vertical annual reading reports, personal reading dashboards, book-note recaps, and shareable year-in-review stories. Use when users want a 9:16 HTML-to-MP4 reading report… |
| `wpds` | WordPress Design System. Apply WordPress's official design tokens, typography, and component patterns to themes and sites. |
| `writing-guidelines` | Review docs/prose for Writing Guidelines compliance. Use when asked to "review my docs", "check writing style", "audit prose", "review docs voice and tone", or "check this page against the writing handbook". |
| `youtube-clipper` | YouTube clip generation and editing with automated workflows — pull source video, slice highlights, add captions, and export. |

## openmotion

OpenMotion: direção, produção e templates de motion design e vídeo.  
Fonte: openmotion

### Skills

| Skill | Descrição |
|---|---|
| `openmotion` | Build and remix playable browser games with OpenGame, or create and edit videos with OpenMotion. Connect to the hosted Cloud Streamable HTTP MCP service with OAuth 2.1 or PAT fallback when missing, auto-skip video templ… |
| `openmotion-ad-script` | OpenMotion — Write a short product video script that plays like content rather than an ad: one angle, a concrete hook, the problem, on-screen proof, a payoff and one call to action, each beat mapped to a visual. Use bef… |
| `openmotion-adaptive-layout` | OpenMotion — Make a product promo where one set of selling points re-flows between desktop, tablet and phone layouts on a dark grid, after a stretched-type opener. Use for design systems, responsive tools, multi-platfor… |
| `openmotion-ai-assistant-tour` | OpenMotion — Make an AI assistant feature tour: orb intro, a prompt that types a real request, a tilted answer card that streams in, and quick result actions. Use for chatbot, copilot and AI feature launches. |
| `openmotion-archive-collage` | OpenMotion — Make a retro biography explainer from paper-puppet cutouts, archive photos, op-art backdrops, big condensed numbers and taped notes on blueprint paper. Use for a person's life story, a founder story or a co… |
| `openmotion-article-illustrations` | OpenMotion — Turn the key ideas of an article into hand-drawn line-illustration cards with a small mascot and handwritten captions. Use for blog posts, newsletters and method write-ups that need a short visual summary. |
| `openmotion-aurora-gradient` | OpenMotion — Make a SaaS hero film on a dark ground with slow, glowing aurora blobs, a short headline and a product dashboard that tilts into view. Use for app and dashboard launches that want a premium landing-page fee… |
| `openmotion-before-after` | OpenMotion — Make a before-and-after product video: show the problem, the product being used, then the visible result with a split wipe and clear labels. Use for cleaning, beauty, haircare, tools and fix-it products. |
| `openmotion-bilingual-captions` | OpenMotion — Add two-line bilingual captions to a talking video: the spoken line on top, its translation underneath, timed and styled as one readable pair. Use for interviews, tutorials and talks published to two langua… |
| `openmotion-bold-type-poster` | OpenMotion — Make a promotion poster built on one oversized word or number with the product overlapping it, plus a matching 3–6 second animated version. Use for launches, offers and benefit highlights. |
| `openmotion-brandkit` | OpenMotion — Prepare a reusable Brandkit and motion-design brief from user-supplied brand facts, assets and references. Use when organizing brand context for a video, not for rendering or editing a project. |
| `openmotion-bubble-field` | OpenMotion — Make a playful brand promo on a full field of bobbing gradient bubbles that clear for heavy serif headlines, with one hero bubble that rolls across the type and floods the screen for the brand word. Use for… |
| `openmotion-caption-styling` | OpenMotion — Restyle the word-timed captions on a talking video and let the user compare a few looks, such as clean sentence captions, bold pop words or a marker box on key words. Use when a talking video needs captions… |
| `openmotion-card-carousel` | OpenMotion — Slide a row of bright benefit cards sideways like a carousel, each card one colour, one icon or object and two or three words. Use for product promos that list features, plans or use cases. |
| `openmotion-cards-and-text` | OpenMotion — Make a two-colour product promo that alternates bold short lines with stacks of duotone photo cards: cards fan in, gather, frame a big number, then line up under the closing line. Use for app launches, offe… |
| `openmotion-chalk-blueprint` | OpenMotion — Sketch the product in thin chalk-white lines on a dark blue grid, then light the key parts in cyan and resolve to the logo. Use for developer tools, APIs and technical product promos. |
| `openmotion-cinematic-logo` | OpenMotion — Reveal a logo like a film studio ident: dark set, warm light rays, drifting dust, a metallic mark drawn in light and a slow camera pull. Use for channel intros, brand openers and premium launch stings. |
| `openmotion-clay-explainer` | OpenMotion — Tell a simple science or story idea with plasticine characters, soft studio light and stop-motion timing. Use for kids' lessons, science basics and friendly brand stories. |
| `openmotion-color-pop-poster` | OpenMotion — Animate a colour-pop promo poster: two high-contrast saturated colours, a huge headline that slams in, the product in the centre and callout arrows. Use for sales, drinks, snacks and launch promos that need… |
| `openmotion-content-cover` | OpenMotion — Read a video or article, pull its strongest line, and lay out a set of cover options in bold and safe styles, then pick and finish one. Use for video thumbnails, social covers and article headers. |
| `openmotion-coral-title-cards` | OpenMotion — Make an app launch video that alternates full-screen coral title cards with phone mockups of the real app. Use for mobile app launches and app store videos. |
| `openmotion-corner-frames` | OpenMotion — Make a clean tech promo where four corner brackets glide from target to target: headline, product card, key number, logo. Use for developer tools, analytics and other technical SaaS. |
| `openmotion-dark-premium-poster` | OpenMotion — Animate a dark premium product poster: near-black stage, one spotlight, slow reveal of the product with a light sweep and refined condensed type. Use for perfume, drinks, audio gear and launch teasers that… |
| `openmotion-design` | Create, revise, version, annotate, import and export HTML Design Studio projects (interactive web/app prototypes, 16:9 slide decks with speaker notes, print-ready documents, website clones, data-backed live artifacts an… |
| `openmotion-design-remix` | OpenMotion — Adapt one of six bundled motion compositions using its MOTION_DESIGN.md, preserving timing and movement while replacing the user's copy. Use for these source-backed examples or as a concrete pattern for a r… |
| `openmotion-design-styles` | OpenMotion — Apply a named design style to a short video: pick one of 21 style cards (Bauhaus, Swiss, Constructivism, Memphis, Pop Art, Risograph, Neo-Brutalism, Art Deco, Liquid Glass, Ink Wash, New Wave and more) or t… |
| `openmotion-director` | Plan and create original motion videos and motion graphics with OpenMotion, including esports recaps, explainers, product demos, and brand films, or first planning how a video should be presented. Also use for narrative… |
| `openmotion-doc-promo` | OpenMotion — Tell a short documentary-style brand story: one real person, a specific moment, honest subtitles, a cut to the product doing its job, and a quiet end card. Use for app and service promos that show a moment… |
| `openmotion-echo-stack-type` | OpenMotion — Stack one word many times in solid and outline rows that echo, offset and collapse to a beat, then resolve to a calm logo end card. Use for punchy product promos, manifestos and feature teasers. |
| `openmotion-edit-to-script` | OpenMotion — Assemble a rough cut from the creator's takes by following their target script line by line, then play it back for review. Use when someone has a script and a folder of recorded takes. |
| `openmotion-editorial-explainer` | OpenMotion — Package a presenter video as a calm news explainer: lined-notebook agenda pages, grey-paper data charts with serif figures and one yellow accent. Use for current affairs, money explainers and data stories r… |
| `openmotion-editorial-poster` | OpenMotion — Make a calm magazine-style poster with generous white space, one object, a large serif word and small grid type, then animate it as a short series. Use for product drops, issue announcements and quiet brand… |
| `openmotion-editorial-webinar` | OpenMotion — Build calm paper-textured course slides with typewriter type, staged timelines, comparisons and checklists, plus a round presenter bubble. Use for lessons, webinars and framework explainers. |
| `openmotion-electric-impact-type` | OpenMotion — Add electric big-number graphics to a presenter video: deep navy backdrop, giant condensed figures that glow white then red, growth bars and one punchline card. Use for startup stories, growth recaps and st… |
| `openmotion-felt-stop-motion` | OpenMotion — Make warm handmade felt scenes with stitched edges, cosy props and stop-motion wobble. Use for gentle brand spots, seasonal greetings and small product stories. |
| `openmotion-flat-beat` | OpenMotion — Make a punchy product promo that hard-cuts full-screen solid colours on the music beat, one rounded word or simple shape per cut, ending on a big wordmark. Use for consumer apps, courses and launches with a… |
| `openmotion-flat-card-explainer` | OpenMotion — Make a SaaS explainer from flat UI cards: scattered windows show the problem, a cursor tidies them, a simple board shows the product working. Use for workflow, task and collaboration tools. |
| `openmotion-flat-lay-product` | OpenMotion — Turn product shots into an overhead flat-lay animation where each item drops onto a coloured surface in rhythm, then the label and price settle. Use for product ranges, kits, bundles and what's-in-the-box p… |
| `openmotion-folder-pop` | OpenMotion — Make a product promo where feature icons burst out of a folder and settle in a ring around the logo. Use for SaaS and all-in-one app launches with 4–8 named features. |
| `openmotion-footage-to-handpainted` | OpenMotion — Turn real footage into a hand-painted look: live clips open into flat, brush-edged painted versions of the same shot, framed by a bold-caps and italic-serif title pair. Use for travel, lifestyle and reflect… |
| `openmotion-game` | Build, remix, validate, and port playable 2D, 3D, and 9:16 browser games (including Playable Ads, WeChat Mini Games, and TapTap H5 packages) across both Stage 1 Cloud MCP local workspaces and Stage 2 cloud-hosted worksp… |
| `openmotion-giant-flip-type` | OpenMotion — Fill the frame edge to edge with giant caps and huge numbers that flip like a split-flap board from one statement to the next. Use for bold product promos, launch stats and countdown-style teasers. |
| `openmotion-glitch-logo-sting` | OpenMotion — Make a 2–4 second glitch logo reveal with RGB split and slice displacement built from editable CSS/SVG layers. Use for openings and end cards of tech, music, gaming and fashion brands. |
| `openmotion-growth-teardown` | OpenMotion — Reverse-engineer how a company grew and turn it into a sourced growth-map video. Use when someone names a company (a competitor, a breakout startup, their own product) and asks how it grew, what moves drove… |
| `openmotion-hand-drawn-explainer` | OpenMotion — Make a narrated explainer in black-and-white line-art cartoon scenes with simple characters, push-ins to the detail that matters and handwritten notes. Use for everyday science, life tips and "why does this… |
| `openmotion-hidden-feature-demo` | OpenMotion — Make a hidden-feature product demo: a hook asks if viewers knew this trick, a close-up shows the exact press or move, and a callout names the result. Use for appliances, gadgets and apps with a useful featu… |
| `openmotion-highlighter-notes` | OpenMotion — Add calm highlighter-note graphics to a presenter video: off-white paper cards, charcoal text and one yellow highlighter stroke on the key line. Use for study tips, book notes and knowledge talks recorded b… |
| `openmotion-in-hand-product` | OpenMotion — Make a close-up in-hand product clip: one hand presents the item against a clean colour backdrop, it turns gently and short benefit tags pop beside it. Use for skincare, gadgets and small products in social… |
| `openmotion-ink-ribbon` | OpenMotion — Make a promo where one glossy ribbon sweeps through the frame and ties together outlined type, icon steps and the product name. Use for fintech, payments and workflow products whose story is a smooth flow f… |
| `openmotion-isometric-card-flight` | OpenMotion — Fly real product screenshots as tilted isometric cards through a shallow 3D space, with bold copy on bright colour cards, settling flat on the key screen. Use for software and app promos with rich UI. |
| `openmotion-juicy-splash-poster` | OpenMotion — Create a juicy splash product poster: liquid bursts around a drink or food pack, fruit pieces fly out, drops freeze mid-air and the flavour name lands. Use for drinks, juices, sauces and snack flavour launc… |
| `openmotion-light-shadow-product` | OpenMotion — Stage a product in warm directional light: window-blind and leaf shadows travel across a plinth, the cast shadow answers the light, and the camera slowly pushes in. Use for skincare, fragrance, home and des… |
| `openmotion-liquid-blob` | OpenMotion — Make a soft product promo where one rounded colour blob splits, stretches, floods the screen and melts into the next scene and finally the app icon. Use for calm consumer apps, planners, wellness and produc… |
| `openmotion-liquid-glass-logo` | OpenMotion — Make a 4 second logo reveal where a glossy glass app icon ripples into focus, then slides aside for the wordmark. Use for app openers, end cards and launch teasers. |
| `openmotion-liquid-logo` | OpenMotion — Make a logo reveal where glossy liquid drops flow in, merge and settle into the logo mark. Use for drinks, beauty, wellness and any brand with a fluid, friendly feel. |
| `openmotion-livestream-clips` | OpenMotion — Cut a recorded livestream sale into short product clips: one product per clip, a real hook first, then proof, the offer and one call to action. Use for live shopping replays that must become posts or ads. |
| `openmotion-magnet-particles` | OpenMotion — Make a minimal brand reveal where a loose cloud of dots is pulled into a line of text, scattered into an orbit, then pulled again into the logo. Use for product intros, collaboration and planning tools, and… |
| `openmotion-manifesto-pop` | OpenMotion — Make a manifesto-style promo: blurred pop-art dots on warm paper, then heavy stacked words building toward the product reveal. Use for brand launches and problem-to-solution teasers. |
| `openmotion-media` | Generate, poll and inspect individual image, video, speech or music assets through openmotion_assets_use after openmotion_media_use discovery (configured Atlas Cloud, fal.ai, WaveSpeedAI or OpenDesign Cloud BYOK provide… |
| `openmotion-monochrome-magazine` | OpenMotion — Package a presenter video as a black-and-white magazine spread: alternating black and warm-white pages, giant keywords that frame the speaker, thin page furniture and an outlined closing line. Use for lifes… |
| `openmotion-motion-graphic-placement` | OpenMotion — Plan where motion graphics go in a talking video: tie each graphic to a line that earns it, such as a number, a list or a quote, match the graphic type to that line and keep face and captions clear. Use for… |
| `openmotion-multi-clips-to-reels` | OpenMotion — Turn a folder of short clips into one vertical reel: review every clip, skip the weak ones, order the keepers and cut them on the beat with a short title. Use for trips, events, product footage and recaps. |
| `openmotion-multicam-edit` | OpenMotion — Sync a multi-camera recording and cut a speaker-follow draft: show whoever is talking, go wide for crosstalk and keep reaction shots short. Use for podcasts, interviews and panels shot on several cameras. |
| `openmotion-mystery-box-reveal` | OpenMotion — Build a playful product reveal around a choice of mystery boxes: pick one, shake, pop the lid and lift the product out with its name and price. Use for launches, drops, giveaways and gift ideas. |
| `openmotion-neon-outline-type` | OpenMotion — Make a dark kinetic-type promo where outlined words glow, fill letter by letter and sit inside nested light frames. Use for hardware, gaming, audio and performance claims that need a bold short tagline. |
| `openmotion-nova-intro` | OpenMotion — Make a cinematic opener on a dark nebula sky: stars spiral in and form a glowing ring, the product name resolves inside it, a mint ripple carries the hook, and the ring returns for the end card. Use for app… |
| `openmotion-one-bit-dither` | OpenMotion — Make a two-colour product promo where pixel-grid dither patterns assemble into shapes, product UI and headline cards. Use for developer tools, infrastructure and SaaS launches that want a crisp technical fe… |
| `openmotion-orange-unfiltered` | OpenMotion — Stamp grainy orange keywords straight onto a presenter video: heavy uppercase words typed in letter by letter around the face, with no boxes or panels. Use for fitness tips, hot takes and outdoor vlogs reco… |
| `openmotion-paper-collage-explainer` | OpenMotion — Make a narrated explainer or story ad from large paper-cutout collage scenes assembled on the narration beats. Use for video essays and explainers with no presenter on camera. |
| `openmotion-paper-diorama` | OpenMotion — Turn a history or process story into layered cut-paper diorama scenes with a slow camera push between paper planes. Use for history lessons, how-it-was-made stories and cultural explainers. |
| `openmotion-paper-map-journey` | OpenMotion — Make a paper-cut map video: a red route drawn between stops with pop-up landmarks and one fact per stop. Use for travel itineraries, destination introductions and expansion stories. |
| `openmotion-paper-stop-motion` | OpenMotion — Explain how something works with flat cut-paper pieces, sticky notes and red marker notes, moved frame by frame. Use for science, engineering and how-it-works explainers. |
| `openmotion-pastel-flat-2d` | OpenMotion — Make a narrated explainer in soft pastel flat 2D scenes: rounded shapes, gentle light changes, small character actions and short uppercase caption chips. Use for product introductions, brand education and c… |
| `openmotion-pixel-art-explainer` | OpenMotion — Explain a topic as a retro pixel-art game scene with a character, a dialogue box and a facts counter. Use for gaming, retro and science topics aimed at a young or playful audience. |
| `openmotion-pop-style` | OpenMotion — Cut a loud pop-art promo: flat primary colour blocks, Ben-Day dots, thick black outlines, speech bubbles, starbursts and a cut every second. Use for app launches, offers and announcements that must stop the… |
| `openmotion-premium-halo` | OpenMotion — Make a high-end product promo on deep blue: a comet draws a glowing halo around the headline, the halo tilts into a light floor, the product rises into it and frosted glass spec chips orbit in. Use for prem… |
| `openmotion-presenter-story` | OpenMotion — Adapt presenter-led videos using reusable motion design recipes for listicles, workflow demonstrations and product walkthroughs. Use with the creator's own footage and measured speech timing to combine spok… |
| `openmotion-production` | Execute local edits, asset or audio replacements, previews, technical troubleshooting, exports, and delivery on an existing OpenMotion project under established creative decisions. Use openmotion-director for narrative,… |
| `openmotion-push-in-type` | OpenMotion — Make a product promo where the camera keeps pushing forward through layers of big words until it lands on the logo. Use for app and SaaS launch teasers, feature one-liners and short brand openers. |
| `openmotion-quantum-particles` | OpenMotion — Make a tech promo where thousands of fine particles drift, gather into shapes, swirl and finally form the logo mark. Use for AI, data, cloud and developer-tool launches. |
| `openmotion-recreate` | Recreate a reference video (a link or file) as the user's own film with OpenMotion: rebuild it as an editable OpenMotion project and hand it over open in the editor, keeping the original content or swapping in the user'… |
| `openmotion-red-pen-archive` | OpenMotion — Add archive-paper graphics to a presenter video where one red pen circles, strikes and corrects claims with cited sources. Use for history, investigations and fact-checks. |
| `openmotion-relight-reveal` | OpenMotion — Reveal a product in a dark scene with sweeping light beams and a final full relight, with short lines of type between passes. Use for premium hardware, security and night-mode product promos. |
| `openmotion-retro-flat-scene` | OpenMotion — Make a two-tone flat illustration story on orange, with a character at a computer, big gesture close-ups and a burst reveal of the product. Use for AI tools and apps that want a warm, story-led promo instea… |
| `openmotion-retro-print-poster` | OpenMotion — Build a two-ink risograph-style poster: cream paper, halftone shapes, condensed type, slight misregistration and grain, with each ink layer stamping in. Use for gigs, events, sales and nostalgic announcemen… |
| `openmotion-ring-mask-reveal` | OpenMotion — Make a flat geometric promo where circles, pills and bars act as masks that open, overlap and carry words between scenes. Use for modular or design-led SaaS products that want a clean, playful brand film. |
| `openmotion-runway-rebel` | OpenMotion — Pair bold white uppercase words with thin yellow serif numerals over a presenter video, plus an occasional full-screen yellow card. Use for creator advice, fashion talk and hot takes recorded by the creator. |
| `openmotion-sale-carousel` | OpenMotion — Turn 3 to 7 sale products into one carousel video: a title card, one card per product with its photo, the regular price struck through, the sale price and a discount badge, then a grid of every pick with th… |
| `openmotion-sale-countdown` | OpenMotion — Make a short sale countdown teaser: giant digits roll down to the true number of days or hours left, then the date, the offer teaser and a call to action. Use when someone asks for a Black Friday or Cyber M… |
| `openmotion-sale-promo` | OpenMotion — Turn one sale offer into a punchy 10 or 15 second promo video: the occasion, the discount, the old price struck through as the new price lands, the promo code with its real deadline, and a call to action. U… |
| `openmotion-shortlist-shorts` | OpenMotion — Cut one long podcast, interview, course or livestream into stand-alone vertical shorts by building a scored shortlist first, then finishing one short for approval before the batch. Use when the user wants c… |
| `openmotion-shot-breakdown` | OpenMotion — Break a reference video into a shot-by-shot board: one card per shot with a frame grab, timecode, shot size, lens, movement, why it cuts there and what it adds to the story. Use before recreating a referenc… |
| `openmotion-shutter-bands` | OpenMotion — Make a bold typographic promo where horizontal colour bands slide across like a shutter to switch between scenes of big condensed words. Use for brand launches, service promos and short social teasers. |
| `openmotion-smooth-wipes` | OpenMotion — Make a punchy product promo where flat colour panels with rounded corners wipe across the frame between big type beats. Use for app launches, offers and short social promos. |
| `openmotion-spec-sheet` | OpenMotion — Add a spec-table overlay to a presenter review: black dot-matrix table, condensed type and a red row for the spec being discussed, with values appearing as they are spoken. Use for gadget, software and pric… |
| `openmotion-splash-float-product` | OpenMotion — Burst a product into a splash with its ingredients — fruit slices, ice, leaves, droplets — that fly out and then hang weightless in layered depth around it. Use for drinks, snacks, beauty and fresh food ads. |
| `openmotion-split-slot-type` | OpenMotion — Cut words into slices that slide apart and reassemble, and spin a slot-machine column to swap one benefit word at a time. Use for product promos that rotate through features, audiences or use cases. |
| `openmotion-step-by-step-tutorial` | OpenMotion — Turn one product into a short how-to: one close-up per step, a big step number, a short caption and a progress bar. Use for accessories, kitchen tools, skincare and gadgets that need a few clear steps. |
| `openmotion-sticker-bounce` | OpenMotion — Make a playful promo where benefits arrive as die-cut stickers with white borders and offset shadows that bounce, stack and wobble. Use for creator tools, social apps and consumer products with short, upbea… |
| `openmotion-sticker-peel` | OpenMotion — Peel each scene off like a sticker to reveal the next: a corner curls, the paper back shows, and the next frame sits underneath. Use for drops, announcements, playful promos and list videos. |
| `openmotion-storyboard-to-motion` | OpenMotion — Turn an approved static storyboard into a multi-shot motion piece where every shot is its own editable composition that settles exactly on its storyboard frame. Use for product promos and launch films plann… |
| `openmotion-storybook-myth` | OpenMotion — Tell a fable, myth or legend as painted picture-book scenes with a parchment text page and drifting light. Use for folk tales, bedtime stories and mythology explainers. |
| `openmotion-surreal-3d-poster` | OpenMotion — Build a surreal 3D product poster: the product stands in a soft sculptural world of tubes, arches or floating forms in one muted palette, with oversized thin type behind it. Use for beauty, wellness and des… |
| `openmotion-talking-head-recreation` | OpenMotion — Re-edit the creator's own talking-head footage with the cutting rhythm and packaging of a reference video they like: punch-ins, caption style, text cards, name tags and pacing, mapped beat by beat to their… |
| `openmotion-template-to-video` | Browse, compare and recommend OpenMotion catalog templates with a visible library preview, or make a video from an existing editable template, project folder, ZIP or selected gallery source. Preserve agreed motion and c… |
| `openmotion-time-freeze` | OpenMotion — Freeze one dramatic moment while the camera keeps moving: splash drops, leaves and people hang in the air, the frame dollies around them, then time resumes. Use for sports, dance, product splashes and actio… |
| `openmotion-translucent-glass` | OpenMotion — Make a soft product promo on layered translucent gradient ribbons: a frosted glass card, short lines that swap one at a time and a thin line icon that changes with each line. Use for calm SaaS launches, pro… |
| `openmotion-velocity-lines` | OpenMotion — Make a fast promo where blue speed streaks, motion-blurred words and pulsing rings sell performance. Use for fitness, sports, delivery and any product whose main claim is speed or power. |
| `openmotion-video-to-template` | Rebuild a reference video (pure motion graphics or mixed media with products, people, or audio) into a reusable editable OpenMotion template with source files, assets, preview, editing guide, and folder or ZIP delivery.… |
| `openmotion-website-launch` | OpenMotion — Make a 15–30 second launch film from a product website, using its real logo, colours, copy and screenshots in one motion style (kinetic type, isometric card flight or chalk blueprint). Use for product and f… |
| `openmotion-whiteboard-doodle` | OpenMotion — Make a narrated whiteboard-doodle explainer: simple line drawings drawn in sync with the voice and a camera that pans along one long board. Use for lessons and step-by-step processes. |
| `openmotion-whiteboard-marker` | OpenMotion — Add hand-written whiteboard graphics to a presenter video: marker keywords in blue and coral, arrows that link ideas as they are said. Use for concept breakdowns and lessons recorded by the creator. |
| `openmotion-wireframe-style` | OpenMotion — Package a presenter video with letter-by-letter wide red keywords, small script lead-ins and quick cuts to hollow line-drawn wireframes of the objects being named. Use for tech, gear and setup talks recorde… |

## produtos-digitais

Produtos digitais de baixo ticket (PDF, workbook, desafio): skill produto-digital para criar e melhorar, agente gestor-de-produtos para decidir o portfólio.  
Fonte: próprio

### Agentes

| Arquivo | Nome | Descrição |
|---|---|---|
| `gestor-de-produtos` | gestor-de-produtos | Use para decidir o que fazer com o portfólio de produtos digitais de baixo ticket: qual produto criar a seguir, qual melhorar, que order bump ou upsell montar, e se um produto deve ser mantido, revisto ou retirado, com… |

### Skills

| Skill | Descrição |
|---|---|
| `produto-digital` | Use para criar ou melhorar um produto digital de baixo ticket de uma marca (PDF, workbook, desafio de 30 dias, devocional, kit de modelos, livro de atividades) para o mercado brasileiro: ideias ranqueadas, especificação… |

## sistema

Ferramentas do próprio repositório: montar-equipe escolhe e instala os agentes e skills certos em cada projeto. Instale no perfil global.  
Fonte: próprio

### Skills

| Skill | Descrição |
|---|---|
| `montar-equipe` | Use no início de um projeto, ou quando o objetivo mudar, para escolher e instalar no projeto os agentes, skills, comandos e regras do repositório central agentes-e-skills. Entrega uma proposta enxuta com o motivo de cad… |

