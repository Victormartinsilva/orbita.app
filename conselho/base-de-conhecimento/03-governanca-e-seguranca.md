---
tema: governanca-e-seguranca
fonte-completa: ../../docs/04-kpis-e-seguranca.md
---

# Governança e segurança

## Prioridade de KPI (nunca inverter)

1. Conversão
2. CPA / CPL
3. CAC
4. Receita
5. ROAS / ROI
6. CTR / CPC / CPM
7. Alcance / Engajamento / Visualizações

Curtidas, alcance e visualizações **nunca** definem sozinhos uma campanha como vencedora. Um vídeo pode viralizar e gerar zero reservas.

## Sistema de 3 níveis de aprovação (por ação)

| Nível | Significado | Exemplos |
|---|---|---|
| Automático | Sem aprovação humana prévia | Relatórios, recomendações, copies, estratégias |
| Aprovação | Exige revisão humana antes de executar | Nova campanha, mudança relevante de orçamento, mudança estratégica |
| Obrigatório aprovar | Nunca automático, em nenhuma fase | Grande aumento de investimento, exclusão, ação de alto impacto financeiro |

## Modelo progressivo de autonomia (por fase do projeto)

Pré-Copiloto → **Copiloto** (fase atual) → Semi-automático → Autopilot com guardrails. É **ortogonal** ao sistema de 3 níveis acima: avançar de fase nunca remove a trava "Obrigatório aprovar".

## Isto agora é código, não só prompt

Ponto central de uma sessão de Conselho (5 perspectivas): governança baseada só em instrução de prompt é uma promessa, não uma trava técnica. Em resposta, foi criado o módulo `governance/` (Python, testado):

- `governance/guardrail.py` — função `avaliar_acao()` decide de forma determinística `permitida` / `pendente_aprovacao` / `bloqueada`. Bloqueia por fail-safe qualquer tipo de ação não mapeado, nunca libera "Obrigatório aprovar", e bloqueia mesmo ações "automáticas" se estourarem o teto de gasto.
- `governance/action_log.py` — trilha de auditoria append-only (`data/action_log.jsonl`).
- `config/governance.yaml` — regras do Kernel (mapeamento tipo de ação → nível, limite de mudanças/dia).
- `client_packs/drone-experience/metas.yaml` — tetos de gasto REAIS do cliente (hoje ainda ilustrativos — ver [06-codigo-e-testes.md](06-codigo-e-testes.md)).
- 12 testes automatizados em `tests/` provam o comportamento (`python3 -m unittest discover -s tests`).

**Trava de roadmap:** nenhuma execução automática real (Fase 6 em diante) deve começar antes de `metas.yaml` ter os números reais do cliente e os testes passarem 100%.

## Relacionados

- [04-roadmap-e-status-atual.md](04-roadmap-e-status-atual.md) — em qual fase a operação está agora
- [06-codigo-e-testes.md](06-codigo-e-testes.md) — detalhe do módulo `governance/`
- [09-decisoes-e-historico.md](09-decisoes-e-historico.md) — o bug do `diretor-cmo` e a decisão de ir para código
