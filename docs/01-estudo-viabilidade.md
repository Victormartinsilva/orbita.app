# Estudo de Viabilidade — Marketing Digital Assistido por IA (Drone Experience)

## 1. Síntese Executiva

**É viável hoje.** A automação de marketing digital assistida por Claude, cobrindo análise de Instagram, Facebook, Google Business Profile, Meta Ads e Google Ads, pode ser implementada com a tecnologia atualmente disponível. Dois pontos sustentam essa conclusão:

- O acesso à Marketing API da Meta é **gratuito** em qualquer porte de conta — o único custo obrigatório é a verba de mídia que a Drone Experience já pretende investir.
- O custo incremental da camada de automação (Claude + orquestração + infraestrutura) fica na faixa de **dezenas a poucas centenas de reais por mês**, valor que não compete com o orçamento de mídia.

**Recomendação de nível inicial: Copiloto, evoluindo para Semi-automático em 2–4 semanas.**

Por quê começar travado e não em piloto automático total: autonomia plena sem supervisão é tecnicamente possível, mas arrisca a saúde da conta de anúncios — especialmente em contas novas ou de baixo volume, que ainda estão no período de confiança da Meta. Mudanças automatizadas agressivas nessa fase podem ser lidas como comportamento suspeito e gerar revisão manual ou suspensão. Além disso, um erro de calibração de regra sem teto de gasto ativo pode consumir orçamento relevante em poucos dias. O caminho recomendado é progressivo: calibrar as regras de decisão com dados reais no modo Copiloto antes de liberar qualquer execução automática.

---

## 2. O que é automatizável hoje

| Automatizável | Exemplos |
|---|---|
| **SIM** | Criar, pausar e editar campanhas, conjuntos de anúncios e anúncios (objetivo, orçamento, cronograma, segmentação) |
| **SIM** | Ajustar orçamento diário/vitalício dentro de regras pré-definidas |
| **SIM** | Extrair métricas (CTR, CPC, CPM, CPL, conversões, alcance, frequência) |
| **SIM** | Gerenciar públicos personalizados e semelhantes (lookalike) |
| **SIM** | Validar criativos contra requisitos técnicos da Meta |
| **SIM** | Gerar e sugerir variações de copy |
| **SIM** | Gerar relatórios em linguagem natural |
| **PARCIAL** | Gerar a imagem/vídeo final do anúncio — depende de ferramenta externa de geração/edição; a peça precisa estar hospedada publicamente para ser referenciada pela API |
| **NÃO** | Aprovar anúncios junto às políticas da Meta — essa revisão é feita exclusivamente pelo próprio Meta |
| **NÃO** | Ignorar limites de gasto ou políticas da plataforma |

---

## 3. Caminhos técnicos de integração

| Critério | (a) MCP (servidor oficial Meta ou provedores como Adspirer) | (b) Aplicação própria na Marketing API |
|---|---|---|
| Setup | Rápido — OAuth, sem App Review próprio | Mais lento — app registrado no Meta for Developers, permissões `ads_management` e `ads_read` |
| Verificação | Não exige verificação de negócio própria | Exige verificação de negócio e App Review (dias úteis a ~3 semanas) |
| Limites de uso | Sujeitos ao plano do provedor (planos gratuitos costumam ter poucas dezenas de chamadas/mês) | Sem depender de limites de terceiros |
| Controle | Depende da infraestrutura do provedor de MCP | Controle total sobre a integração |
| Indicado para | Início rápido, validação, contas pequenas/médias, testes do modo Copiloto/Semi-automático | Produção e escala, quando o volume de chamadas ou a criticidade da operação exigir controle total |

**Leitura prática:** para a Drone Experience começar, o caminho MCP tende a ser suficiente — é mais rápido de configurar e o volume de chamadas inicial (Copiloto/Semi-automático, conta em calibração) provavelmente cabe nos limites de planos gratuitos ou de entrada. A aplicação própria vira relevante quando o volume de campanhas/chamadas crescer ou quando o negócio decidir escalar a operação com Autopilot.

---

## 4. Estimativa de custo por porte de conta

> Importante: os valores abaixo cobrem **apenas a camada de automação** (Claude + orquestração + infraestrutura). A **verba de mídia é definida pela Drone Experience e paga diretamente à Meta/Google** — não está incluída nesta estimativa. O acesso à Marketing API da Meta é gratuito em todos os portes. Câmbio de referência aproximado usado na proposta original: US$1 ≈ R$5,40 (sujeito a variação).

| Porte | Faixa de mídia mensal | API Claude | Infraestrutura/orquestração | Nível de automação recomendado |
|---|---|---|---|---|
| Starter | até R$5 mil/mês | ~US$5–30/mês | ~R$0–50/mês | Copiloto → Semi-automático |
| Growth | R$5–20 mil/mês | ~US$20–80/mês | ~R$50–200/mês | Semi-automático |
| Scale | acima de R$20 mil/mês | ~US$80–300+/mês | ~R$200–600/mês | Semi-automático → Autopilot com guardrails |

Notas complementares:
- Ferramentas SaaS prontas de terceiros (no-code) somam **R$100–500/mês adicionais** caso sejam usadas no lugar de um app próprio ou MCP.
- Composição do custo de Claude: Sonnet 5 (~US$2/milhão tokens de entrada, ~US$10/milhão de saída) é adequado à maior parte das análises e relatórios; Haiku 4.5 (~US$1/milhão entrada, ~US$5/milhão saída) serve para checagens de rotina de alto volume e baixo custo. Cache de prompt reduz o custo de contexto repetido em até 90% em leituras subsequentes. O consumo real de tokens tende a ser baixo para operações de porte pequeno/médio como a da Drone Experience no início.

---

## 5. Riscos e mitigações

| Risco | Mitigação |
|---|---|
| Conta nova sinalizada como suspeita pela Meta | Ritmo de mudança controlado + aumento gradual de autonomia + App Review oficial quando aplicável |
| Erro de regra consome orçamento rapidamente | Teto de gasto diário obrigatório + alertas em tempo real + limite de mudanças por dia |
| Anúncio reprovado por política da Meta | Validação prévia de criativos/copy contra as políticas da plataforma + checagem de categoria de anúncio especial quando aplicável ao nicho |
| Dependência de disponibilidade da API | Monitoramento e alertas de falha + fallback documentado para operação manual |
| Decisões automatizadas sem trilha de auditoria | Log completo de toda ação, com o motivo e o dado que a gerou |

---

## 6. Requisitos que a Drone Experience precisa fornecer

Para viabilizar o início do projeto, a Drone Experience precisa disponibilizar:

1. Acesso administrativo ao Business Manager e à conta de anúncios Meta.
2. Documentação para verificação de negócio, caso o caminho escolhido seja app próprio.
3. Definição de teto de gasto diário/mensal e de metas de performance (ex.: CPL máximo aceitável).
4. Aprovação inicial da linha editorial e dos criativos base.
5. Um ponto de contato responsável por decisões acima dos limites definidos (as ações classificadas como "Obrigatório aprovar" — ver `docs/04-kpis-e-seguranca.md`).

---

## 7. Aplicação ao caso Drone Experience

> **Correção (2026-08-30):** a versão original desta seção partia de uma leitura errada do
> briefing — assumia que a Drone Experience vendia passeios/experiências de voo de drone
> diretamente a turistas (B2C). O mapeamento real do Instagram
> (`client_packs/drone-experience/conhecimento-instagram.md`) mostra que a Drone Experience é
> uma **agência de marketing audiovisual multi-nicho (B2B)**: produz vídeos com drone, Reels e
> gestão de Meta Ads *para outros negócios* (hotéis-fazenda, restaurantes, academias, pet
> shops, imobiliárias, barbearias, espaços de eventos, construtoras — 27 clientes já
> identificados). O texto abaixo foi reescrito para refletir isso.

A Drone Experience vende **serviço de produção de conteúdo e mídia paga para outras empresas**
— uma compra B2B, tipicamente mais deliberada que um produto de consumo por impulso, mas ainda
fortemente decidida pela qualidade percebida do portfólio (o vídeo é a prova do serviço).
Hipótese de priorização inicial, **a ser validada com dados reais assim que o histórico de
campanhas existir**:

- **Video Analyzer com prioridade alta desde o início.** O vídeo continua sendo o ativo
  criativo central — mas agora como **portfólio/prova de trabalho** que convence um dono de
  hotel, restaurante ou academia a contratar a agência, não como o produto final vendido a um
  consumidor. Padronizar a avaliação técnica (qualidade, enquadramento, aderência a requisitos
  da plataforma) e comercial (gancho, clareza da oferta, CTA) de cada vídeo continua sendo uma
  das primeiras entregas do projeto.
- **Meta Ads/Instagram tendem a ter prioridade sobre Google Ads no início — mas por outro
  motivo.** Não é "produto de compra por impulso": é que a própria operação já tem mais de
  1.000 Reels publicados, conta verificada e um padrão de co-marcação com os 27+ clientes
  atendidos (a Drone Experience aparece creditada nos posts dos próprios clientes) — ou seja,
  já existe prova social e alcance orgânico consolidados em Meta/Instagram para amplificar com
  mídia paga. Google Ads continua relevante para capturar donos de negócio já pesquisando
  ativamente por algo como "agência de vídeo para redes sociais [cidade]" ou "filmagem com
  drone para hotel/restaurante/academia" — intenção de compra de serviço, não de passeio.
- **Essa priorização é uma hipótese de trabalho, não uma decisão definitiva.** A alocação real
  de orçamento entre Meta Ads e Google Ads deve ser recalculada com base em objetivo, histórico,
  margem e desempenho real — exatamente como já previsto no briefing do cliente. O exemplo
  ilustrativo de orçamento de teste (Meta Ads R$1.800, Google Ads R$900, Testes R$300, Total
  R$3.000) reflete essa lógica de proporção, mas os valores finais devem vir da leitura de
  dados reais, não de uma distribuição fixa.
- **KPIs de conversão continuam soberanos.** Curtidas, alcance e visualizações não substituem
  CPA, CAC, ROAS e receita como critério de decisão — um Reel pode viralizar e não gerar um
  único orçamento solicitado por um lojista de verdade. Essa disciplina de priorização de KPI
  (detalhada no documento `04-kpis-e-seguranca.md`) é o que evita que o volume de mídia social
  vire uma falsa métrica de sucesso.
