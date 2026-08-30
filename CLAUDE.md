# Marketing AI — DroneExperience.marketing

Equipe virtual de marketing digital, operada por subagentes do Claude Code, para a Drone Experience — agência de marketing audiovisual multi-nicho (drone, Reels, IA, Meta Ads) que atende outros negócios como clientes (ver `client_packs/drone-experience/conhecimento-instagram.md`). Este arquivo é o índice do projeto — comece por aqui.

## O que é este projeto

Baseado em dois documentos do cliente (na raiz: `Projeto_Marketing_AI_DroneExperience.pdf` e `Proposta_Automacao_Meta_Ads_Claude.pdf`), este diretório implementa a proposta como um projeto real de Claude Code: 6 subagentes especializados, documentação de viabilidade/governança, e templates operacionais prontos para uso — pensado para começar em modo **Copiloto** (somente leitura e sugestão) e evoluir de forma gradual e auditável.

## Por onde começar

1. Leia `docs/01-estudo-viabilidade.md` — é viável, com qual nível de automação começar, e por quê.
2. Leia `docs/02-arquitetura-equipe.md` — os 6 agentes, como se relacionam, e como invocá-los.
3. Siga `docs/05-conexao-apis-passo-a-passo.md` para conectar Instagram, Facebook, Google Business Profile, Meta Ads e Google Ads.
4. Use `docs/06-checklist-teste-fase1-fase2.md` para validar, com dados reais, que a Fase 1 e a Fase 2 estão funcionando antes de avançar.

## Estrutura do projeto

```
.claude/agents/          → os 6 subagentes (definição/persona de cada um)
docs/                     → viabilidade, arquitetura, roadmap, KPIs/segurança, conexão de APIs, checklist de teste, design system, expansão multicliente
prompts/                  → prompt mestre do sistema + template de "Reunião dos Agentes"
templates/                → video score, dashboard executivo, motor de orçamento, log de contas
config/                   → governance.yaml (regras do Kernel) + .env.example (variáveis de API, copiar para .env, nunca commitar)
governance/               → ENFORCEMENT EM CÓDIGO dos 3 níveis de aprovação e tetos de gasto (não é só prompt — ver docs/04, seção 4.1)
client_packs/             → dado específico de cada cliente (hoje só drone-experience/: cliente.yaml, metas.yaml)
tests/                    → testes automatizados do módulo governance/ (rodar: `python3 -m unittest discover -s tests`)
design/                   → protótipo navegável "Órbita" e tokens de design (visão de produto, ver docs/07-design-system.md)
conselho/                 → subprojeto de análise multi-perspectiva (Contrário/Primeiros Princípios/Expansionista/Outsider/Executor) + base de conhecimento do projeto
app/                      → APLICAÇÃO REAL (FastAPI + frontend estático) — console Órbita rodando de verdade, ver app/README.md
```

### Documentos (`docs/`)

| Arquivo | Conteúdo |
|---|---|
| `01-estudo-viabilidade.md` | Viabilidade técnica/comercial, o que é automatizável hoje, MCP vs. app próprio, custo por porte de conta, riscos, requisitos do cliente |
| `02-arquitetura-equipe.md` | Mapa dos 6 agentes, fluxo de trabalho entre eles, como invocar |
| `03-roadmap-fases.md` | Roadmap único de 8 fases (setup → Copiloto → Semi-automático → Autopilot com guardrails) |
| `04-kpis-e-seguranca.md` | Prioridade de KPIs, sistema de aprovação em 3 níveis por ação, modelo progressivo de autonomia por fase, governança |
| `05-conexao-apis-passo-a-passo.md` | Passo a passo técnico para conectar Meta e Google (credenciais, permissões, App Review, segurança) |
| `06-checklist-teste-fase1-fase2.md` | Checklist prático para validar a conexão de dados (Fase 1) e o padrão de avaliação de vídeo (Fase 2) com casos reais |
| `07-design-system.md` | Design system "Órbita" — linguagem visual (cockpit), tokens, 8 componentes-assinatura (inclui o chat do Conselho), protótipo em `design/prototipo-orbita.html` |
| `08-expansao-multicliente.md` | Arquitetura Kernel + Client Pack para levar o projeto de cliente único (Drone Experience) a produto multicliente |

### Agentes (`.claude/agents/`)

| Agente | Papel |
|---|---|
| `analista-marketing` | Diagnóstico a partir de dados brutos |
| `gerente-marketing` | Estratégia e plano de ação a partir do diagnóstico |
| `diretor-cmo` | Decisão final (Reunião dos Agentes, alçada de aprovação) |
| `video-analyzer` | VIDEO SCORE técnico e comercial de cada criativo |
| `meta-ads` | Estrutura de campanhas Meta Ads/Instagram Ads |
| `google-ads` | Estrutura de campanhas Google Ads |

Invoque qualquer um via ferramenta Agent com `subagent_type` igual ao nome acima (ex.: `analista-marketing`).

### Conselho (`conselho/` + `.claude/agents/conselho-*`)

Subprojeto separado para responder perguntas sobre o próprio projeto (não sobre a operação de marketing da Drone Experience) a partir de 5 perspectivas divergentes + um presidente que sintetiza:

| Agente | Papel |
|---|---|
| `conselho-contrario` | Risk Lens — a falha fatal, o ponto cego |
| `conselho-primeiros-principios` | Zero-Base — reconstrói da base de fatos atômicos |
| `conselho-expansionista` | Upside Lens — a maior versão possível, apostas assimétricas |
| `conselho-outsider` | Cold Read — o que um estranho sem contexto concluiria |
| `conselho-executor` | Action Lane — uma única ação concreta, em 60 minutos |
| `conselho-presidente` | Sintetiza os 5 relatórios em Consenso / Tensão / Veredicto / Próximo passo |

Protocolo completo: `prompts/conselho-protocolo.md`. Os 6 agentes leem `conselho/base-de-conhecimento/` (10 arquivos temáticos + índice, cross-referenciados) antes de responder — essa base resume o estado real do projeto (o que existe, o que falta, decisões já tomadas) e é o que evita respostas genéricas ou desatualizadas. Ver `conselho/README.md` para a arquitetura e o plano de evolução (Fase 1 hoje: Q&A; Fase 2: ferramentas reais; Fase 3: chatbot).

### Templates (`prompts/` e `templates/`)

- `prompts/prompt-mestre.md` — instrução central do sistema (regras, aprovação em 3 níveis, formato de decisão).
- `prompts/reuniao-agentes.md` — template + exemplo de "Reunião dos Agentes" para decisões relevantes.
- `templates/video-score.md` — ficha de avaliação de vídeo (10 critérios + Motor de Conteúdo).
- `templates/dashboard-executivo.md` — dashboard periódico do Diretor/CMO.
- `templates/motor-orcamento.md` — distribuição de orçamento entre canais.
- `templates/log-de-contas.md` — registro de contas/credenciais conectadas (sem valores secretos).

## Regras que todo agente segue

1. Sempre orientado por dados, objetivo comercial e orçamento.
2. Diagnóstico, estratégia e decisão são etapas separadas — cada agente cuida de uma.
3. Todo vídeo é avaliado técnica e comercialmente (via `video-analyzer`) antes de virar mídia.
4. Notas de 0 a 100 para criativos quando houver material suficiente.
5. Métrica de vaidade (curtidas, alcance, visualizações) nunca decide sozinha se algo é vencedor.
6. Prioridade de KPI: Conversão > CPA/CPL > CAC > Receita > ROAS/ROI > CTR/CPC/CPM > Alcance/Engajamento/Visualizações.
7. Toda recomendação vem com o motivo.
8. Dado insuficiente é declarado como tal — nunca é inventado.
9. Alteração financeira relevante passa pelo sistema de aprovação em 3 níveis (Automático / Aprovação / Obrigatório aprovar — ver `docs/04-kpis-e-seguranca.md`, aplicado em código em `governance/`).
10. Ciclo contínuo: analisar → decidir → executar → medir → otimizar.

Regra 9 tem enforcement técnico, não só textual: nenhuma execução real de ação deve acontecer sem passar por `governance.avaliar_acao()` primeiro — ver `docs/04-kpis-e-seguranca.md`, seção 4.1.

## Aplicação real (`app/`)

Antes da Fase 1 (conexão de dados reais), o console Órbita já existe como aplicação de verdade,
não só protótipo: FastAPI (Python) + frontend estático, rodando com `uvicorn app.main:app --reload`
a partir da raiz. Governança (`governance.avaliar_acao`) e portfólio (`client_packs/`) já são
reais; desempenho de campanha e VIDEO SCORE ainda mostram estado explícito de "sem dado real"
até a Fase 1 conectar Meta/Google. O chat do Conselho chama o Gemini de verdade quando
`GEMINI_API_KEY` está configurada em `config/.env`, e cai para um mock rotulado quando não está.
Detalhe completo: `app/README.md`.

## Estado atual do projeto

Em preparação para a **Fase 1** (conexão de dados) e **Fase 2** (padrão de vídeo) do roadmap — ver `docs/06-checklist-teste-fase1-fase2.md` para a lista do que falta validar antes de considerar essas fases concluídas. Nenhuma credencial de Meta/Google está conectada nem execução automática habilitada; a aplicação (`app/`) já está de pé, aguardando essas conexões para deixar de mostrar estados vazios.

## Visão de produto (além do cliente-piloto)

Em paralelo à operação da Drone Experience, o projeto também tem uma frente de produto: `docs/07-design-system.md` define a interface "Órbita" (protótipo navegável em `design/prototipo-orbita.html`, tokens em `design/tokens.css`) e `docs/08-expansao-multicliente.md` define como separar o motor de agentes (Kernel, invariante) do conhecimento específico de cada cliente (Client Pack), para atender múltiplos clientes sem fork de prompt. Isso é trabalho de visão de produto — não bloqueia nem substitui a operação da Fase 1/2 da Drone Experience, que continua sendo a prioridade imediata.
