# KPIs e Segurança — Marketing Digital Assistido por IA (Drone Experience)

## 1. Prioridade de KPIs

A equipe virtual de agentes avalia toda campanha, criativo e público na seguinte ordem de prioridade. Um nível só é considerado bom se o(s) nível(is) acima dele também estiverem bons — melhorar um KPI de baixo nível nunca compensa piorar um de nível mais alto.

| Prioridade | KPI | Por que importa mais que o próximo nível |
|---|---|---|
| 1 | **Conversão** | É o evento que paga a conta — reserva/venda efetiva. Sem conversão, nenhum outro número tem valor prático. |
| 2 | **CPA / CPL** | Mede quanto custa gerar cada conversão/lead. Uma campanha pode converter e ainda assim ser inviável se o custo por aquisição for alto demais. |
| 3 | **CAC** | Amplia o CPA para o custo total de aquisição de cliente, considerando todo o funil, não só a última campanha — evita otimizar uma campanha isolada às custas do negócio como um todo. |
| 4 | **Receita** | Confirma que o volume de conversões geradas está de fato se traduzindo em faturamento, e não apenas em leads baratos que não fecham. |
| 5 | **ROAS / ROI** | Relaciona receita ao investimento — mostra se a operação é lucrativa, não apenas se gera receita bruta. |
| 6 | **CTR / CPC / CPM** | Indicadores de eficiência de mídia (quão bem o anúncio atrai clique/atenção pelo custo). Úteis para diagnóstico, mas não decidem sozinhos se a campanha é boa. |
| 7 | **Alcance / Engajamento / Visualizações** | Indicadores de exposição e ressonância do conteúdo. Servem para entender comportamento e ajustar criativos, mas ficam no fim da fila de decisão. |

> **Aviso crítico:** curtidas, alcance e visualizações **nunca** definem sozinhos uma campanha ou criativo como vencedor. Um vídeo pode viralizar em alcance e visualizações e gerar zero reservas — isso é um alerta de desalinhamento entre atenção e conversão, não um sucesso. A decisão de escalar, pausar ou duplicar sempre passa primeiro pelos KPIs 1 a 5.

---

## 2. Sistema de 3 níveis de aprovação por AÇÃO

Este sistema classifica **cada tipo de ação** que os agentes podem propor ou executar, independente de em qual fase do projeto a operação está.

| Nível | O que significa | Exemplos concretos |
|---|---|---|
| **Automático** | Executado sem necessidade de aprovação humana prévia | Gerar análises e relatórios; gerar recomendações; escrever copies e variações de anúncio; elaborar estratégias; extrair e consolidar métricas; validar criativo contra requisitos técnicos da plataforma |
| **Aprovação** | Executado somente depois de revisão e aprovação humana | Criar uma nova campanha; alterar orçamento de forma relevante; mudar segmentação/público de uma campanha ativa; mudanças estratégicas de posicionamento ou linha editorial |
| **Obrigatório aprovar** | Nunca é executado automaticamente, em nenhuma fase do projeto, sem aprovação humana explícita | Grandes aumentos de investimento; exclusão de campanhas, conjuntos ou dados; qualquer ação de alto impacto financeiro |

---

## 3. Modelo progressivo de autonomia por FASE DO PROJETO

Este é um sistema **diferente e ortogonal** ao de cima: ele descreve o quanto de execução automática está liberado *naquele momento do projeto*, e evolui conforme a conta amadurece e o histórico se consolida (ver `03-roadmap-fases.md`).

| Fase | O que a IA faz | Quem aprova/executa | Risco |
|---|---|---|---|
| **Nível 1 — Copiloto** | Sugere ações (pausar, realocar orçamento, testar novo criativo) | Cliente aprova e executa manualmente cada ação | Baixo |
| **Nível 2 — Semi-automático** | Executa ações de rotina dentro de regras pré-aprovadas (ex.: pausar se CPL ultrapassar o teto definido) | Cliente define as regras e revisa relatório periódico | Baixo-médio (com teto de gasto ativo) |
| **Nível 3 — Autopilot com guardrails** | Cria, testa e ajusta campanhas autonomamente dentro de limites amplos definidos pelo cliente | Revisão humana periódica (semanal/quinzenal) e aprovação acima do teto | Médio (exige conta madura e histórico consolidado) |

**Como os dois sistemas se relacionam:** o modo de fase (Copiloto/Semi-automático/Autopilot) define o quanto de automação de rotina está ligado; o nível de ação (Automático/Aprovação/Obrigatório aprovar) define o teto dessa automação, ação por ação. Avançar de fase amplia o que passa a ser tratado como "Automático" dentro das regras aprovadas — **mas nunca remove a trava "Obrigatório aprovar"**. Mesmo em Autopilot com guardrails, um grande aumento de investimento ou a exclusão de uma campanha continuam exigindo aprovação humana explícita.

---

## 4. Governança

Toda ação executada pelos agentes, em qualquer fase, segue estas regras de governança:

- **Log completo de toda ação:** o quê foi feito, quando, por quê, e qual dado gerou a decisão. Nenhuma ação automática ocorre sem deixar rastro auditável.
- **Teto de gasto diário e mensal obrigatório:** nunca é ultrapassado sem aprovação humana explícita, independentemente da fase de automação vigente.
- **Limite de número de mudanças por dia:** evita que um erro de calibração de regra se propague rapidamente e consuma orçamento antes de ser detectado.
- **Alertas em tempo real:** qualquer anomalia (gasto acelerando, CPL disparando, queda abrupta de conversão) gera alerta imediato à equipe responsável.
- **Fallback documentado para operação manual:** em caso de falha ou indisponibilidade da API, existe um procedimento manual definido para que a operação de campanhas não fique parada nem sem controle.

### 4.1. Isto não vive só em prompt

As regras acima (3 níveis de aprovação, teto de gasto, limite de mudanças/dia, log de toda ação) são aplicadas de verdade pelo módulo `governance/` (código Python, com testes automatizados em `tests/`), não apenas por instrução textual aos agentes. A função `governance.avaliar_acao()` decide de forma determinística se uma ação proposta é `permitida`, `pendente_aprovacao` ou `bloqueada` — inclusive bloqueando por fail-safe qualquer tipo de ação que não esteja explicitamente mapeado em `config/governance.yaml`. Toda decisão é gravada de forma append-only em `data/action_log.jsonl` via `governance.registrar()`.

Isso existe porque uma revisão do projeto encontrou um bug real: um agente (`diretor-cmo`) chegou, por erro de prompt, a se dar autoridade para dispensar aprovação humana em certos casos. Um prompt pode ter esse tipo de bug de novo — o guardrail em código não depende de o agente "se lembrar" da regra. Nenhuma execução real de campanha deve acontecer sem passar primeiro por `avaliar_acao()`.

Os tetos de gasto usados pelo guardrail vêm do Client Pack do cliente (`client_packs/drone-experience/metas.yaml`), não são um número fixo no código — isso é o que permite o mesmo `governance/` (Kernel) atender outros clientes no futuro sem alteração (ver `08-expansao-multicliente.md`).

---

## 5. Riscos específicos de conta nova/pequena e aplicação à Drone Experience

Contas novas ou de baixo volume de investimento estão no período de confiança da Meta — mudanças automatizadas agressivas nessa fase podem ser interpretadas como comportamento suspeito e levar a revisão manual ou até suspensão da conta. Além disso, sem teto de gasto ativo, um erro de calibração de regra pode consumir orçamento relevante em poucos dias.

Para a Drone Experience, isso se traduz em uma recomendação direta:

- **Começar com verba de teste modesta** — o exemplo ilustrativo do briefing (Meta Ads R$1.800, Google Ads R$900, Testes R$300, total R$3.000/mês) é um ponto de partida razoável para essa fase de calibração, não um valor definitivo.
- **Operar em modo Copiloto desde o dia 1**, sem exceção, até que haja histórico suficiente de campanhas e desempenho para justificar a passagem para Semi-automático.
- **Ativar o teto de gasto diário desde a primeira campanha**, mesmo em Copiloto, como rede de segurança caso qualquer ação manual saia da regra combinada.
- **Não pular etapas de autonomia:** a evolução para Autopilot com guardrails só deve ser considerada depois que a conta acumular histórico consolidado de performance — pular direto para lá, especialmente em conta nova, é o cenário de maior risco descrito neste documento.
