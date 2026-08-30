---
tema: roadmap-e-status
fonte-completa: ../../docs/03-roadmap-fases.md
documento-vivo: true
---

# Roadmap e status atual

> **Documento vivo.** Esta seção "Onde estamos hoje" deve ser atualizada sempre que uma fase avançar de verdade — não quando um documento sobre a fase for escrito, mas quando o critério de sucesso da fase for atingido com dado real.

## Onde estamos hoje (última atualização: 2026-08-30)

- **Fase 1 (conexão de dados) e Fase 2 (padrão de vídeo): NÃO iniciadas com dado real.** Nenhuma credencial de Instagram, Facebook, Google Business Profile, Meta Ads ou Google Ads está conectada. Nenhum vídeo real passou pelo `video-analyzer` ainda.
- **A aplicação real já existe e roda de verdade** (`app/`, FastAPI + frontend estático, testada e no ar localmente) — não é mais só protótipo estático. Governança (`governance.avaliar_acao`) e portfólio (`client_packs/`) já são dados/lógica reais nessa aplicação; desempenho de campanha e VIDEO SCORE mostram estado explícito de "sem dado real" até a Fase 1 conectar APIs de verdade. Ver `app/README.md`.
- **O que existe é a aplicação + especificação + infraestrutura de suporte**, não a execução com dado de cliente: os 6 agentes, a documentação de viabilidade/governança/roadmap, o guia de conexão de API, o checklist de teste, o módulo de governança em código (`governance/`, testado) e agora a aplicação (`app/`) que os expõe numa interface.
- **Trabalho de visão de produto** (design system "Órbita", arquitetura multicliente Kernel/Client Pack) já existe em paralelo, mas é explicitamente secundário à validação do cliente-piloto.
- **Subprojeto Conselho** (`conselho/`) foi criado em 2026-08-30 para responder perguntas sobre o projeto a partir desta base de conhecimento — e desde então também está acessível de dentro da aplicação real (`app/`), via chat, com fallback honesto para Gemini não configurado.

## As 8 fases (visão completa em `docs/03-roadmap-fases.md`)

| Fase | O que é | Status |
|---|---|---|
| 1 | Setup dos agentes + conexão de dados | Especificado, não executado |
| 2 | Padrões de análise de vídeo e relatórios | Especificado, não executado |
| 3 | Biblioteca de ofertas/públicos/criativos | Não iniciado |
| 4 | Dados e dashboards consolidados | Não iniciado |
| 5 | Modo Copiloto (sugestão, execução manual) | Modo-alvo declarado, ainda sem dado real fluindo |
| 6 | Modo Semi-automático | Bloqueado até `metas.yaml` ter números reais + testes de `governance/` passando |
| 7 | Integração completa via API/MCP + histórico | Não iniciado |
| 8 | Autopilot com guardrails | Não iniciado (exige conta madura e histórico) |

## Próxima ação concreta pendente

Executar o Bloco 1 do `docs/06-checklist-teste-fase1-fase2.md`: confirmar acesso administrativo da Drone Experience ao Business Manager e às contas de anúncio, seguir `docs/05-conexao-apis-passo-a-passo.md`, e puxar a primeira extração real de dados. Isso depende do cliente fornecer acesso — não é algo que se resolve só dentro deste repositório.

## Relacionados

- [05-conexao-de-apis-e-credenciais.md](05-conexao-de-apis-e-credenciais.md) — o que falta tecnicamente para a Fase 1
- [03-governanca-e-seguranca.md](03-governanca-e-seguranca.md) — a trava de código antes da Fase 6
- [09-decisoes-e-historico.md](09-decisoes-e-historico.md) — histórico completo de como chegamos até aqui
