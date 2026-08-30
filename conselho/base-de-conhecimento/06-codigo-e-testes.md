---
tema: codigo-e-testes
fonte-completa: ../../governance/
---

# Código e testes

Este é o único código real do projeto além do protótipo de design (`design/prototipo-orbita.html` — ver [07-design-e-produto-orbita.md](07-design-e-produto-orbita.md)). Tudo aqui é Python 3, biblioteca padrão + PyYAML, sem dependências pesadas.

## `governance/` — enforcement técnico do sistema de aprovação

| Arquivo | Função |
|---|---|
| `models.py` | `SolicitacaoAcao`, `Decisao`, enums `NivelAprovacao` e `StatusDecisao` |
| `config.py` | `carregar_config(cliente_id)` — mescla Kernel (`config/governance.yaml`) + Client Pack (`client_packs/<cliente>/metas.yaml`) |
| `guardrail.py` | `avaliar_acao(...)` — a função central; decide `permitida` / `pendente_aprovacao` / `bloqueada` |
| `action_log.py` | `registrar()`, `ler_log()`, `gasto_acumulado()` — trilha de auditoria append-only em `data/action_log.jsonl` |

Nenhum desses módulos chama de fato a API da Meta/Google — eles só decidem se uma ação PODE ser executada. A execução real é responsabilidade de um código futuro (Fase 7 do roadmap) que ainda não existe.

## `client_packs/drone-experience/`

- `cliente.yaml` — identidade do cliente (nicho, praça, ICP) — vários campos ainda como `"a definir"`.
- `metas.yaml` — tetos de gasto e metas. **Valores ainda ilustrativos** (herdados do exemplo do briefing: R$3.000/mês). Precisam ser substituídos pelos números reais da Drone Experience antes de qualquer execução automática valer a pena de confiar.

## `app/` — a aplicação real (FastAPI)

Console Órbita rodando de verdade (`uvicorn app.main:app --reload`), não mais só protótipo
estático. Reaproveita `governance/` diretamente (mesmo processo Python, sem duplicar lógica).

| Rota | O que faz | Real ou mock? |
|---|---|---|
| `GET /api/portfolio` | Lista clientes a partir de `client_packs/*/cliente.yaml` + `metas.yaml` | Real (identidade/tetos); desempenho marcado `disponivel:false` |
| `POST /api/avaliar-acao` | Chama `governance.avaliar_acao()` e grava no log | Real |
| `GET /api/aprovacoes` | Ações com status `pendente_aprovacao` | Real (hoje vazio) |
| `GET /api/auditoria` | Log completo de ações avaliadas | Real (hoje vazio) |
| `POST /api/conselho` | Chat do Conselho | Mock por padrão; real se `GEMINI_API_KEY` estiver em `config/.env` |

O chat do Conselho (`app/services/conselho.py`) lê o corpo de cada `.claude/agents/conselho-*.md`
(a persona) e injeta toda esta base de conhecimento como contexto antes de chamar a API do
Gemini — os arquivos `.md` continuam sendo a única fonte de verdade das personas. Detalhe
completo, incluindo por que subagentes do Claude Code não podem ser chamados diretamente por
um backend web: `app/README.md`.

## `tests/`

12 testes (`unittest`, biblioteca padrão) em `test_guardrail.py` e `test_action_log.py`. Rodar com:

```
python3 -m unittest discover -s tests
```

Cobrem: ação automática dentro do teto é permitida; nível "Aprovação" sempre fica pendente; "Obrigatório aprovar" sempre bloqueia; tipo de ação desconhecido bloqueia por fail-safe; estouro de teto diário/mensal bloqueia mesmo ação automática; limite de mudanças/dia força aprovação; log é append-only e isola gasto por cliente. Status na última execução: **100% passando**.

## Por que este código existe

Resposta direta a uma sessão de Conselho: a governança baseada só em prompt já tinha produzido um bug real (`diretor-cmo` se autoconcedendo alçada). Ver [09-decisoes-e-historico.md](09-decisoes-e-historico.md).

## Relacionados

- [03-governanca-e-seguranca.md](03-governanca-e-seguranca.md) — as regras que este código aplica
- [08-expansao-multicliente.md](08-expansao-multicliente.md) — por que `governance/` já lê de `client_packs/` em vez de ter números fixos
