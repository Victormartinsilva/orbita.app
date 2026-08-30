# Órbita — Marketing AI DroneExperience.marketing

Equipe virtual de marketing digital, operada por subagentes do Claude Code, para a Drone
Experience — agência de marketing audiovisual multi-nicho (drone, Reels, IA, Meta Ads).

Este repositório contém o projeto completo: os 6 subagentes de marketing, o Conselho (6
subagentes de análise crítica), a governança-como-código que aprova/bloqueia ações
financeiras, e a aplicação real (`app/`) que expõe tudo isso num console web.

Para o mapa completo do projeto, comece por [CLAUDE.md](CLAUDE.md).

## Rodar localmente

```bash
python -m venv .venv
.venv\Scripts\activate       # Windows (PowerShell: .venv\Scripts\Activate.ps1)
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

Abra http://127.0.0.1:8000. Detalhes do que é dado real vs. mock: [app/README.md](app/README.md).

Rodar os testes: `python -m unittest discover -s tests`.

## Configurar variáveis de ambiente

Copie `config/.env.example` para `config/.env` e preencha as chaves reais (nunca commite
esse arquivo — já está no `.gitignore`). Sem `GEMINI_API_KEY`, o Órbita Chat funciona em
modo mock, rotulado como tal.

## Deploy na Vercel

O projeto já inclui `vercel.json` e `api/index.py` (reexporta o FastAPI de `app/main.py`).
Para publicar:

1. Importe este repositório em vercel.com → New Project.
2. Em Environment Variables, configure `GEMINI_API_KEY` (e as demais de
   `config/.env.example`, se/quando forem usadas) — nunca via arquivo commitado.
3. Deploy. Framework preset pode ficar "Other"; o `vercel.json` já define o build.

**Limitação conhecida:** o guardrail de governança (`governance/action_log.py`) grava a
trilha de auditoria em `data/action_log.jsonl`, um arquivo local. Funções serverless da
Vercel têm sistema de arquivos somente leitura fora de `/tmp`, e `/tmp` não é persistente
entre invocações — ou seja, a fila de Aprovações e a Auditoria não retêm histórico real
nesse ambiente (bom para demonstrar a interface e o Conselho; não para operação real).
Levar a aplicação a produção com esses dados persistentes exige trocar esse armazenamento
por algo externo (ex.: banco Postgres/KV) antes da Fase 1 do roadmap.

## Estrutura

Ver [CLAUDE.md](CLAUDE.md#estrutura-do-projeto).
