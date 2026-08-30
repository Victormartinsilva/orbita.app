---
tema: arquitetura-de-agentes
fonte-completa: ../../docs/02-arquitetura-equipe.md
---

# Arquitetura de agentes (equipe de marketing)

Seis subagentes do Claude Code, definidos em `.claude/agents/`, cada um com escopo próprio — nunca misturando diagnóstico, estratégia e decisão na mesma persona.

| Agente | Arquivo | Missão |
|---|---|---|
| `analista-marketing` | `.claude/agents/analista-marketing.md` | Transformar dados brutos em diagnóstico objetivo |
| `gerente-marketing` | `.claude/agents/gerente-marketing.md` | Transformar diagnóstico em plano de ação |
| `diretor-cmo` | `.claude/agents/diretor-cmo.md` | Decisão estratégica final (conduz a "Reunião dos Agentes") |
| `video-analyzer` | `.claude/agents/video-analyzer.md` | VIDEO SCORE técnico e comercial de cada criativo |
| `meta-ads` | `.claude/agents/meta-ads.md` | Estrutura campanhas Meta Ads/Instagram Ads |
| `google-ads` | `.claude/agents/google-ads.md` | Estrutura campanhas Google Ads (captura de intenção de busca) |

## Cadeia de decisão

A cadeia fixa é **Analista → Gerente → Diretor/CMO**. Video Analyzer, Meta Ads e Google Ads são especialistas acionados sob demanda pelos três primeiros — não são etapas obrigatórias em toda análise (esse ponto já foi corrigido numa revisão anterior; o design original de um agente tinha isso errado).

```
Dados → ANALISTA (diagnóstico, aciona Video Analyzer se suspeitar de criativo)
      → GERENTE (estratégia; aciona Meta Ads / Google Ads para execução técnica)
      → DIRETOR/CMO (decisão final; só ele aprova ações "Obrigatório aprovar")
      → Execução (no nível de automação vigente) → Monitoramento → novo ciclo
```

## Como invocar

Ferramenta Agent, `subagent_type` igual ao nome exato da tabela acima (ex.: `analista-marketing`).

## Bug já corrigido (relevante para não repetir)

Uma revisão encontrou o `diretor-cmo` com uma falha de prompt que permitia à IA se dar autoridade para dispensar aprovação humana em ações de nível "Aprovação". Foi corrigido no prompt, e depois endereçado de forma mais forte em código — ver [03-governanca-e-seguranca.md](03-governanca-e-seguranca.md).

## Relacionados

- [03-governanca-e-seguranca.md](03-governanca-e-seguranca.md) — as regras que todo agente deve obedecer
- `prompts/prompt-mestre.md` — instrução central compartilhada por todos
- `prompts/reuniao-agentes.md` — template da "Reunião dos Agentes" conduzida pelo Diretor
