# Motor de Orçamento

Template usado pelo `gerente-marketing` (proposta) e validado pelo `diretor-cmo` (decisão) para recomendar como distribuir um investimento total disponível entre Meta Ads, Google Ads e Testes.

Segue o sistema de aprovação em 3 níveis do `prompts/prompt-mestre.md`: toda realocação de orçamento acima do nível "Automático" precisa passar por aprovação.

## Exemplo ilustrativo de formato (referência original do cliente)

*Este exemplo é apenas ilustrativo do formato de apresentação — não é uma proporção fixa a ser repetida em toda recomendação.*

| Canal | Valor | % do total |
|---|---|---|
| Meta Ads | R$ 1.800 | 60% |
| Google Ads | R$ 900 | 30% |
| Testes | R$ 300 | 10% |
| **Total** | **R$ 3.000** | **100%** |

## Template de recomendação

- **Investimento total disponível:** [...]
- **Período de referência:** [...]
- **Objetivo do momento:** [ex.: captar leads / escalar vendas / lançar oferta / reconhecimento]

| Canal | Valor | % do total | Justificativa |
|---|---|---|---|
| Meta Ads | [...] | [...] | [...] |
| Google Ads | [...] | [...] | [...] |
| Testes | [...] | [...] | [...] |
| **Total** | [...] | 100% | — |

**Nível de aprovação necessário:** [Automático / Aprovação / Obrigatório aprovar]

## Fatores que devem mover a distribuição

A proporção entre canais nunca deve ser fixa — ela deve responder a estes fatores:

- **Objetivo do momento** — captar leads (fase de topo/meio de funil, favorece canais de descoberta como Meta Ads) vs. escalar vendas (favorece o canal com CPA/CAC comprovadamente mais eficiente, seja ele qual for).
- **Histórico de desempenho por canal** — CPA e ROAS recentes de cada canal devem pesar mais que preferência ou hábito. Canal com CPA subindo e ROAS caindo deve perder participação relativa, mesmo que historicamente tenha sido o principal.
- **Margem do produto/serviço** — pacotes com margem maior toleram CAC mais alto e podem sustentar testes mais agressivos; pacotes de margem apertada exigem CPA/CAC mais rígidos antes de qualquer aumento de verba.
- **Sazonalidade** — datas comemorativas que aquecem os nichos-cliente da agência (Dia dos Namorados/Dia das Mães para restaurantes e eventos, verão/temporada de turismo para os clientes de hotelaria e náutico, início de ano para academias) aumentam a demanda potencial por conteúdo desses clientes e podem justificar antecipar orçamento; baixa temporada favorece manter verba mais conservadora e concentrada em testes de novos ângulos.
- **Maturidade da conta** — conta nova (pouco histórico de dados) deve reservar proporção maior de teste, já que ainda não há canal "vencedor" comprovado; conta madura (com histórico consistente de CPA/ROAS) deve concentrar mais orçamento no canal vencedor e reduzir a fatia de teste proporcionalmente, sem nunca zerá-la.

## Régua mínima de teste

Independentemente de haver um canal claramente vencedor, **nunca alocar menos de 10% do orçamento total** para testar novos ângulos, públicos ou criativos. Isso evita estagnação e dependência excessiva de um único canal ou criativo, e garante um fluxo constante de novas hipóteses validadas para o ciclo analisar → decidir → executar → medir → otimizar.

## Lembrete de aprovação

Toda realocação de orçamento que ultrapasse o nível "Automático" — ou seja, qualquer alteração relevante de orçamento, mudança estratégica de canal ou grande aumento de investimento — deve ser submetida ao sistema de aprovação em 3 níveis antes de ser executada por `meta-ads` ou `google-ads`. Nunca executar uma realocação de orçamento sem essa validação.
