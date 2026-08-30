---
título: Arquitetura da Equipe — Marketing AI DroneExperience.marketing
---

# Arquitetura da Equipe

Este documento define a estrutura de agentes que compõe o "departamento de marketing digital assistido por IA" da Drone Experience. Cada agente é implementado como um **subagente do Claude Code** (`.claude/agents/*.md`), com missão, escopo e regras de decisão próprios, mas compartilhando o mesmo conjunto de KPIs e regras de governança.

## Mapa de agentes

| Agente | Arquivo | Missão | Principais responsabilidades |
|---|---|---|---|
| Analista | `.claude/agents/analista-marketing.md` | Transformar dados em diagnóstico | Métricas, vídeos, concorrência, tendências, relatórios |
| Gerente | `.claude/agents/gerente-marketing.md` | Transformar diagnóstico em ação | Estratégia, campanhas, públicos, criativos, testes |
| Diretor / CMO | `.claude/agents/diretor-cmo.md` | Tomar decisões estratégicas | Metas, prioridades, orçamento, crescimento, ROI |
| Video Analyzer | `.claude/agents/video-analyzer.md` | Avaliar criativos | Qualidade técnica, gancho, retenção, CTA e conversão |
| Meta Ads | `.claude/agents/meta-ads.md` | Planejar mídia social | Campanhas, conjuntos, anúncios, públicos e testes |
| Google Ads | `.claude/agents/google-ads.md` | Capturar intenção de busca | Palavras-chave, negativas, conversões e CPA |

## Fluxo de trabalho entre agentes

```
Dados (Instagram, Facebook, GBP, Meta Ads, Google Ads)
        │
        ▼
   ANALISTA  ──► diagnóstico (aciona VIDEO ANALYZER quando suspeitar de problema de criativo)
        │
        ▼
   GERENTE  ──► estratégia + plano de ação (aciona VIDEO ANALYZER para novos criativos; usa META ADS e GOOGLE ADS como especialistas de execução)
        │
        ▼
  DIRETOR/CMO ──► decisão final (prioridade, orçamento, risco; pode acionar ANALISTA ou VIDEO ANALYZER para validar antes de decidir)
        │
        ▼
  Execução (nível de automação vigente) ──► Monitoramento ──► novo ciclo
```

A cadeia de decisão é sempre Analista → Gerente → Diretor/CMO; Video Analyzer, Meta Ads e Google Ads são especialistas acionados pelos três primeiros conforme a necessidade de cada ciclo, não etapas fixas obrigatórias em toda análise. Esse fluxo é o mesmo ciclo descrito no documento do cliente (seção 12, *Fluxo Autônomo de Operação*): coleta → diagnóstico → avaliação de criativos (quando aplicável) → estratégia → prioridade → preparação de campanhas → execução → monitoramento → otimização → novo ciclo.

## Por que subagentes do Claude Code (e não um único prompt)

- **Separação de responsabilidade**: cada agente tem escopo e "voz" próprios (analítico vs. comercial vs. executivo), evitando que uma única persona misture diagnóstico, estratégia e decisão — a regra nº 2 do prompt mestre do cliente.
- **Escalabilidade**: novos canais (ex. TikTok Ads, CRM, WhatsApp) entram como novos agentes especialistas, sem reescrever os agentes existentes.
- **Auditabilidade**: cada agente pode ser invocado isoladamente para revisão ou depuração de uma etapa específica do funil de decisão.
- **Reuso**: o mesmo time de agentes pode ser reaplicado a outras contas/clientes trocando apenas os dados de entrada e metas.

## Como invocar

Dentro deste diretório, no Claude Code, use a ferramenta Agent com `subagent_type` igual ao nome do agente (ex.: `analista-marketing`, `gerente-marketing`, `diretor-cmo`, `video-analyzer`, `meta-ads`, `google-ads`). Ver [prompts/prompt-mestre.md](../prompts/prompt-mestre.md) para o guia rápido de uso e [04-kpis-e-seguranca.md](04-kpis-e-seguranca.md) para as regras de governança que todos os agentes devem obedecer.
