# Roadmap Consolidado — Marketing Digital Assistido por IA (Drone Experience)

Este roadmap unifica as 7 fases do briefing do cliente com as 4 fases e prazos da proposta técnica de automação de Meta Ads. Não existem dois roadmaps paralelos: as fases abaixo são a única linha do tempo do projeto.

## Como ler cada fase

Cada fase indica dois níveis, que respondem a perguntas diferentes e são **ortogonais** entre si (detalhados no documento `04-kpis-e-seguranca.md`):

- **Nível de aprovação por ação** (Automático / Aprovação / Obrigatório aprovar): classifica cada *tipo de ação* que o sistema pode executar, independente da fase do projeto.
- **Modo de automação da fase** (Copiloto / Semi-automático / Autopilot com guardrails): descreve o quanto de execução está liberada para acontecer *sem intervenção manual a cada ação* naquele momento do projeto.

Ou seja: mesmo depois de o projeto evoluir para Autopilot, uma ação marcada como "Obrigatório aprovar" continua exigindo aprovação humana — o avanço de fase nunca remove essa trava.

---

## Fase 1 — Setup do projeto e dos agentes (Semanas 1–2)

**Objetivo:** criar a estrutura de agentes no Claude e conectar as fontes de dados básicas.

**Atividades principais:**
- Criar o projeto no Claude Code e configurar os agentes da equipe virtual (Analista, Gerente, Diretor/CMO, Video Analyzer, Meta Ads, Google Ads).
- Conectar Marketing API da Meta (via MCP ou app próprio) e iniciar extração de dados históricos de Instagram, Facebook, Google Business Profile, Meta Ads e Google Ads.
- Montar o pipeline básico de dados (Bronze → Silver → Gold) para consolidar as métricas diariamente.

**Entregável:** ambiente conectado + primeiro relatório de baseline.

**Nível de aprovação por ação:** Automático (análises e relatórios apenas — nenhuma ação de campanha é executada nesta fase).
**Modo de automação da fase:** Pré-Copiloto (somente leitura e diagnóstico).

**Depende do cliente:** acesso administrativo ao Business Manager e à conta de anúncios Meta; definição de qual caminho técnico usar (MCP ou app próprio); se app próprio, início da documentação de verificação de negócio.

---

## Fase 2 — Padrões de análise de vídeo e relatórios (Semanas 1–3, em paralelo à Fase 1)

**Objetivo:** estabelecer os critérios que o Video Analyzer e os relatórios da equipe virtual vão usar para todo o restante do projeto.

**Atividades principais:**
- Criar padrão de avaliação técnica de vídeo (qualidade, enquadramento, requisitos técnicos da plataforma) e comercial (gancho, clareza da oferta, CTA).
- Definir o formato e a periodicidade dos relatórios de cada agente (Analista, Gerente, Diretor/CMO).
- Validar criativos existentes contra os requisitos técnicos da Meta.

**Entregável:** guia de avaliação de vídeo + template de relatório padronizado.

**Nível de aprovação por ação:** Automático.
**Modo de automação da fase:** Pré-Copiloto.

**Depende do cliente:** aprovação inicial da linha editorial e dos criativos base.

---

## Fase 3 — Biblioteca de ofertas, públicos e criativos (Semanas 2–4)

**Objetivo:** estruturar o repositório de referência que os agentes de mídia paga vão usar para montar e otimizar campanhas.

**Atividades principais:**
- Consolidar ofertas/pacotes de serviço da agência (produção de vídeo/Reels, social media, gestão de Meta Ads, por nicho de cliente) em formato estruturado — ver `client_packs/drone-experience/conhecimento-instagram.md` para os serviços e nichos já identificados.
- Mapear públicos-alvo (incluindo personalizados e semelhantes/lookalike) a partir dos dados históricos.
- Organizar o acervo de criativos (vídeos e imagens) por oferta e por público.

**Entregável:** biblioteca de ofertas/públicos/criativos pronta para uso pelos agentes.

**Nível de aprovação por ação:** Automático (curadoria e organização; nenhuma criação de campanha ainda).
**Modo de automação da fase:** Pré-Copiloto.

**Depende do cliente:** validação das ofertas e do posicionamento de cada uma.

---

## Fase 4 — Conexão de dados e dashboards (Semanas 3–4)

**Objetivo:** ter visibilidade consolidada e confiável de todas as fontes antes de iniciar qualquer sugestão de ação.

**Atividades principais:**
- Finalizar conexão de todas as fontes de dados (Instagram, Facebook, Google Business Profile, Meta Ads, Google Ads).
- Consolidar o pipeline Bronze/Silver/Gold por campanha, anúncio e público.
- Montar o dashboard de acompanhamento com os KPIs priorizados (investimento, leads, vendas, CPA, ROAS, CTR, conversão, melhor criativo, melhor público, ação recomendada).

**Entregável:** dashboard operacional + pipeline de dados consolidado.

**Nível de aprovação por ação:** Automático.
**Modo de automação da fase:** Pré-Copiloto.

**Depende do cliente:** nenhuma decisão adicional além do acesso já concedido na Fase 1.

---

## Fase 5 — Modo Copiloto (Semanas 3–4, correndo junto com o fim da Fase 4)

**Objetivo:** começar a gerar recomendações de ação com base em dados reais, sem executar nada automaticamente.

**Atividades principais:**
- Claude passa a gerar análises e sugestões diárias/periódicas (pausar, realocar orçamento, testar novo criativo, ajustar segmentação).
- Equipe da Drone Experience revisa cada sugestão e executa manualmente o que aprovar.
- Calibrar as regras de decisão (metas de CPL, tetos de gasto, sinais de fadiga de criativo) com base no que se observa na prática.

**Entregável:** regras de decisão calibradas com dados reais.

**Nível de aprovação por ação:** Aprovação (toda ação de campanha passa por revisão humana antes de ser executada).
**Modo de automação da fase:** Copiloto.

**Depende do cliente:** definição de teto de gasto diário/mensal e metas de performance (ex.: CPL máximo); disponibilidade de um ponto de contato para revisar e aprovar as sugestões diárias.

---

## Fase 6 — Modo Semi-automático (Mês 2)

**Objetivo:** liberar execução automática apenas para ações de rotina já validadas no Copiloto, dentro de regras e tetos pré-aprovados.

> **Trava não negociável de entrada nesta fase:** nenhuma execução automática real começa antes de `client_packs/drone-experience/metas.yaml` estar preenchido com os tetos de gasto e metas REAIS da Drone Experience (os valores atuais são ilustrativos, herdados do briefing) e de `python3 -m unittest discover -s tests` passar 100% (ver `governance/`, módulo que aplica em código o sistema de aprovação em 3 níveis — não é aceitável avançar para execução automática com a governança vivendo só em prompt).

**Atividades principais:**
- Implementar as regras de otimização calibradas na Fase 5 como automações de rotina (ex.: pausar automaticamente se CPL ultrapassar o teto definido).
- Manter monitoramento contínuo, alertas em tempo real e revisão periódica de relatório pela equipe.
- Ajustar orçamento entre Meta Ads e Google Ads com base no desempenho real acumulado (não mais em proporção fixa de teste).

**Entregável:** redução mensurável de tempo manual operacional.

**Nível de aprovação por ação:** Automático para ações de rotina dentro de regra pré-aprovada (ex.: pausar, realocar orçamento dentro do teto); Aprovação para mudanças estratégicas ou de orçamento fora da regra; Obrigatório aprovar para qualquer ação de alto impacto financeiro.
**Modo de automação da fase:** Semi-automático (risco baixo-médio, com teto de gasto sempre ativo).

**Depende do cliente:** validação formal das regras de rotina antes de ativá-las; confirmação do teto de gasto vigente.

---

## Fase 7 — Integração completa via API/MCP e histórico de decisão (Mês 2 em diante, contínuo)

**Objetivo:** consolidar a integração técnica (API própria, se o volume justificar) e começar a construir o histórico de performance que torna as decisões futuras cada vez mais precisas.

**Atividades principais:**
- Se o volume de chamadas/campanhas justificar, migrar de MCP para aplicação própria na Marketing API (App Review, permissões `ads_management`/`ads_read`).
- Consolidar histórico de performance por campanha/criativo/público como base de aprendizado contínuo dos agentes.
- Ampliar o uso do histórico para prever fadiga de criativo, sazonalidade e padrões de público vencedor.

**Entregável:** integração técnica madura + base de histórico de performance em uso ativo pelos agentes.

**Nível de aprovação por ação:** mesma lógica da fase anterior — Automático para rotina, Aprovação para mudanças relevantes, Obrigatório aprovar para alto impacto.
**Modo de automação da fase:** Semi-automático, evoluindo conforme o histórico se consolida.

**Depende do cliente:** aprovação para eventual App Review (documentação de verificação de negócio), caso se decida migrar para app próprio.

---

## Fase 8 — Autopilot com guardrails (Mês 3 em diante)

**Objetivo:** ampliar a autonomia de criação e ajuste de campanha, mantendo travas de segurança e revisão humana periódica.

**Atividades principais:**
- Liberar criação, teste e ajuste autônomo de campanhas dentro de limites amplos definidos pela Drone Experience.
- Manter revisão periódica (semanal ou quinzenal) do desempenho e das decisões tomadas pelos agentes.
- Consolidar relatório executivo recorrente para a diretoria/CMO.

**Entregável:** operação madura, com relatório executivo recorrente e menor necessidade de intervenção manual no dia a dia.

**Nível de aprovação por ação:** Automático para a maior parte da rotina; Aprovação para mudanças estratégicas; Obrigatório aprovar continua exigindo aprovação humana mesmo neste estágio — Autopilot amplia o que é automático dentro de regra, não remove a trava de alto impacto financeiro.
**Modo de automação da fase:** Autopilot com guardrails (requer conta madura e histórico consolidado — pré-requisito das fases anteriores).

**Depende do cliente:** definição dos limites amplos de autonomia; manutenção do ponto de contato responsável pela revisão periódica.

---

## Resumo em uma linha do tempo

| Fase | Prazo aproximado | Modo de automação |
|---|---|---|
| 1. Setup de agentes e conexão inicial | Semanas 1–2 | Pré-Copiloto |
| 2. Padrões de vídeo e relatórios | Semanas 1–3 | Pré-Copiloto |
| 3. Biblioteca de ofertas/públicos/criativos | Semanas 2–4 | Pré-Copiloto |
| 4. Dados e dashboards | Semanas 3–4 | Pré-Copiloto |
| 5. Modo Copiloto | Semanas 3–4 | Copiloto |
| 6. Modo Semi-automático | Mês 2 | Semi-automático |
| 7. Integração completa + histórico | Mês 2 em diante | Semi-automático |
| 8. Autopilot com guardrails | Mês 3 em diante | Autopilot com guardrails |

Os prazos são aproximados e dependem da velocidade de resposta da Drone Experience nos pontos marcados como "depende do cliente" em cada fase, especialmente acesso ao Business Manager, definição de teto de gasto e aprovação de linha editorial.
