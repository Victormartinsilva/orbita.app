---
tema: conexao-de-apis
fonte-completa: ../../docs/05-conexao-apis-passo-a-passo.md
documento-vivo: true
---

# Conexão de APIs e credenciais

## Estado real (última atualização: 2026-08-30)

**Nenhuma credencial está conectada.** `config/.env.example` existe como template; nenhum `.env` real foi criado nesta máquina/projeto até agora. `templates/log-de-contas.md` está vazio de registros reais (só tem a linha de exemplo fictícia).

## O que precisa ser conectado (Fase 1)

| Fonte | Caminho recomendado | Credenciais principais |
|---|---|---|
| Instagram + Facebook + Meta Ads | MCP primeiro, app próprio se o volume crescer | `META_APP_ID`, `META_ACCESS_TOKEN`, `META_AD_ACCOUNT_ID`, `META_PAGE_ID`, `META_IG_BUSINESS_ID` |
| Google Ads | App próprio via Google Cloud + Centro de API | `GOOGLE_ADS_DEVELOPER_TOKEN`, `GOOGLE_ADS_CLIENT_ID`, `GOOGLE_ADS_CLIENT_SECRET`, `GOOGLE_ADS_REFRESH_TOKEN`, `GOOGLE_ADS_CUSTOMER_ID` |
| Google Business Profile | Acesso via API é restrito e demorado — plano B é extração manual do painel enquanto o acesso não é aprovado | `GBP_ACCOUNT_ID`, `GBP_LOCATION_ID` |

Guia completo passo a passo: `docs/05-conexao-apis-passo-a-passo.md`. Segurança de credenciais: nunca commitar `.env` (coberto por `.gitignore`); registrar toda credencial gerada em `templates/log-de-contas.md` (sem o valor secreto, só o registro de que existe).

## Por que isso bloqueia a Fase 1 e a Fase 2

Sem essas conexões, o `analista-marketing` não tem dado real para diagnosticar, e o `video-analyzer` não tem vídeo/desempenho real para calibrar o VIDEO SCORE. Ver critério de sucesso em `docs/06-checklist-teste-fase1-fase2.md`.

## Relacionados

- [04-roadmap-e-status-atual.md](04-roadmap-e-status-atual.md) — por que isso é o gargalo atual do projeto
- [03-governanca-e-seguranca.md](03-governanca-e-seguranca.md) — os tetos de gasto que passam a valer assim que houver execução real
