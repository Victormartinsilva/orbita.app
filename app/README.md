# Órbita — aplicação real

Console real do Marketing AI DroneExperience.marketing, evoluindo o protótipo estático
(`design/prototipo-orbita.html`) para uma aplicação de verdade: FastAPI (Python) servindo
um frontend estático, com o módulo `governance/` já plugado de forma real (não mock).

## Rodar localmente

```bash
pip install -r app/requirements.txt
python -m uvicorn app.main:app --reload
```

Use `python -m uvicorn ...` (não só `uvicorn ...`) — no Windows, a pasta `Scripts` do pip
(onde o executável `uvicorn.exe` fica) frequentemente não está no PATH em instalações por
usuário, e o comando bare `uvicorn` não é reconhecido. Chamando via `python -m`, o Python
encontra o módulo sem depender do PATH. Se `python` também não for reconhecido no PowerShell,
tente `py -m uvicorn app.main:app --reload`.

Abra http://127.0.0.1:8000 — a partir da **raiz do projeto** (o app importa `governance/` e
lê `client_packs/`, `conselho/base-de-conhecimento/` e `.claude/agents/` por caminho relativo
à raiz).

## O que é real hoje vs. o que é mock

| Tela | Dado | Fonte |
|---|---|---|
| Console multicliente | Identidade e tetos do cliente | **Real** — `client_packs/*/cliente.yaml` + `metas.yaml` |
| Console multicliente | Desempenho (leads, CPA, ROAS) | **Sem dado** (estado explícito) — nenhuma API conectada ainda |
| Painel do cliente | Teste do guardrail | **Real** — chama `governance.avaliar_acao()` de verdade e grava em `data/action_log.jsonl` |
| Fila de aprovações | Ações pendentes | **Real** — lê o log real (hoje vazio, porque nada real aconteceu ainda) |
| VIDEO SCORE | Nota de criativos | **Sem dado** (estado explícito) — depende do agente `video-analyzer` rodar sobre um vídeo real |
| Trilha de auditoria | Toda ação avaliada | **Real** — mesmo log da fila de aprovações, sem filtro de status |
| Órbita Chat | Resposta das 5 perspectivas + veredicto | **Mock por padrão** — vira real ao configurar `GEMINI_API_KEY` (ver `config/.env.example`) |

Nada aqui fabrica número — onde não há dado real, a tela diz isso explicitamente (mesma
regra 8 do projeto: dado insuficiente se declara, nunca se inventa).

## Configurar o chat do Conselho de verdade

1. Gere uma chave em `aistudio.google.com/apikey` — **nunca reaproveite uma chave que já foi
   colada em algum chat, log ou mensagem**; se isso já aconteceu, revogue-a primeiro.
2. Copie `config/.env.example` para `config/.env` e preencha `GEMINI_API_KEY`.
3. Reinicie o servidor. O badge "Exemplo · sem GEMINI_API_KEY" some assim que a chave for
   detectada e a primeira chamada funcionar.

Se a chamada ao Gemini falhar por qualquer motivo (chave inválida, quota, rede), o serviço
(`app/services/conselho.py`) cai de volta para o modo mock automaticamente, em vez de quebrar
a tela — o motivo do erro fica disponível na resposta (campo `erro`) para depuração.

## Ponto de arquitetura importante

Os subagentes `.claude/agents/conselho-*.md` são uma funcionalidade do **Claude Code**
(invocados pela ferramenta Agent dentro de uma sessão de chat) — este backend web não
consegue chamá-los diretamente. `app/services/conselho.py` reaproveita o **texto** de cada
persona (a fonte de verdade continua sendo os arquivos `.md`) e o envia como instrução de
sistema para a API do Gemini, que é quem responde de fato aqui. Editar a persona de um
conselheiro é feito num único lugar (`.claude/agents/conselho-*.md`); o backend só lê.

## Próximo passo real

Nenhuma credencial de Meta/Google está conectada ainda — isso é a Fase 1 do roadmap
(`docs/03-roadmap-fases.md`), não algo que a aplicação resolve sozinha. O objetivo desta
aplicação é deixar o console pronto para, no momento em que a Fase 1 conectar dados de
verdade, só trocar a fonte (hoje "sem dado real ainda") por uma chamada real à API —
sem redesenhar nada.
