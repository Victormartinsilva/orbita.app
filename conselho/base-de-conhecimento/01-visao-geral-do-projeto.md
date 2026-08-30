---
tema: visao-geral
fonte-completa: ../../docs/01-estudo-viabilidade.md
---

# Visão geral do projeto

## O que é

**Marketing AI — DroneExperience.marketing** é uma equipe virtual de marketing digital, operada por subagentes do Claude Code, para a **Drone Experience** — uma **agência de marketing audiovisual multi-nicho (B2B)**: produz vídeos com drone, Reels e gerencia Meta Ads *para outros negócios* (hotéis-fazenda, restaurantes, academias, pet shops, imobiliárias, barbearias, espaços de eventos, construtoras — ver [client_packs/drone-experience/conhecimento-instagram.md](../../client_packs/drone-experience/conhecimento-instagram.md) para os 27 clientes já identificados). **Correção (2026-08-30):** a leitura inicial do briefing assumiu, por causa do nome "Drone Experience", que o negócio vendia passeios de drone a turistas (B2C) — o mapeamento real do Instagram do cliente mostrou que é o oposto: uma agência que atende múltiplos nichos. A proposta original do cliente (`Projeto_Marketing_AI_DroneExperience.pdf`, na raiz do projeto) descreve uma "equipe autônoma de marketing, performance e conteúdo" com papéis separados (Analista, Gerente, Diretor/CMO) apoiados por especialistas (Video Analyzer, Meta Ads, Google Ads), analisando Instagram, Facebook, Google Business Profile, Meta Ads e Google Ads.

Um segundo documento (`Proposta_Automacao_Meta_Ads_Claude.pdf`) trouxe a viabilidade técnica/comercial de automatizar campanhas Meta Ads com Claude + Marketing API, incluindo custo, arquitetura em camadas e um modelo progressivo de autonomia (Copiloto → Semi-automático → Autopilot com guardrails). Os dois documentos foram fundidos em uma implementação real neste diretório.

## Por que existe

Reduzir o trabalho operacional de diagnóstico, criação de estratégia e otimização de campanhas — sem tirar a decisão estratégica das mãos de um humano responsável. O objetivo declarado no briefing é "transformar a Drone Experience em uma operação mais escalável, orientada por dados, capaz de reduzir tarefas repetitivas de planejamento e análise."

## O que NÃO é (ainda)

Não é um sistema que já executa ações reais em contas de anúncio. Nenhuma credencial de API está conectada (ver [05-conexao-de-apis-e-credenciais.md](05-conexao-de-apis-e-credenciais.md)). A operação está desenhada para começar em modo **Copiloto** — só leitura e sugestão, execução sempre manual — e evoluir de forma gradual e auditável (ver [04-roadmap-e-status-atual.md](04-roadmap-e-status-atual.md)).

## Prioridade de negócio (nunca esquecer)

O sistema prioriza resultado comercial sobre métrica de vaidade, nesta ordem: **Conversão > CPA/CPL > CAC > Receita > ROAS/ROI > CTR/CPC/CPM > Alcance/Engajamento/Visualizações.** Detalhe completo em [03-governanca-e-seguranca.md](03-governanca-e-seguranca.md).

## Relacionados

- [02-arquitetura-de-agentes.md](02-arquitetura-de-agentes.md) — como a equipe virtual é estruturada
- [04-roadmap-e-status-atual.md](04-roadmap-e-status-atual.md) — onde a implementação está agora
- Documento completo: `docs/01-estudo-viabilidade.md`
