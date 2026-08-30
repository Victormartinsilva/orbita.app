"""Log de ações — a trilha de auditoria exigida por docs/04-kpis-e-seguranca.md:
'o quê foi feito, quando, por quê, e qual dado gerou a decisão'.

Formato: JSON Lines (um registro JSON por linha) em data/action_log.jsonl.
Append-only por design: nenhuma função aqui edita ou apaga uma linha já gravada.
Uma trilha de auditoria que pode ser reescrita não é uma trilha de auditoria.
"""
from __future__ import annotations

import json
import threading
from datetime import datetime, timezone
from pathlib import Path

from .models import Decisao, SolicitacaoAcao

RAIZ = Path(__file__).resolve().parent.parent
LOG_PATH = RAIZ / "data" / "action_log.jsonl"

# Protege a sequência ler -> decidir -> gravar contra corrida entre requisições
# concorrentes (ex.: dois POST /api/avaliar-acao quase simultâneos lendo o mesmo
# gasto_acumulado antes de qualquer um dos dois gravar sua própria ação, ambos
# passando no teto e juntos furando-o). Só serializa dentro do mesmo processo —
# ver app/routers/governanca.py para o uso.
LOCK = threading.Lock()


def registrar(solicitacao: SolicitacaoAcao, decisao: Decisao) -> dict:
    """Grava uma linha no log e retorna o registro gravado (uso: exibir ao usuário,
    incluir num relatório do templates/dashboard-executivo.md, etc.)."""
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

    registro = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "agente": solicitacao.agente,
        "cliente_id": solicitacao.cliente_id,
        "tipo_acao": solicitacao.tipo_acao,
        "valor": solicitacao.valor,
        "motivo": solicitacao.motivo,
        "dado_origem": solicitacao.dado_origem,
        "nivel_base": decisao.nivel_base.value,
        "status": decisao.status.value,
        "motivo_decisao": decisao.motivo_decisao,
    }

    with LOG_PATH.open("a", encoding="utf-8") as arquivo:
        arquivo.write(json.dumps(registro, ensure_ascii=False) + "\n")

    return registro


def ler_log() -> list[dict]:
    """Lê todo o log gravado até agora (uso: relatórios, dashboard, auditoria manual)."""
    if not LOG_PATH.exists():
        return []
    with LOG_PATH.open(encoding="utf-8") as arquivo:
        return [json.loads(linha) for linha in arquivo if linha.strip()]


def gasto_acumulado(cliente_id: str, dia: str | None = None, mes: str | None = None) -> tuple[float, float]:
    """Soma o valor das ações já EXECUTADAS (status 'permitida') para o cliente,
    no dia (formato YYYY-MM-DD) e mês (YYYY-MM) informados — usa hoje/mês atual (UTC)
    por padrão. Ações bloqueadas ou pendentes de aprovação não contam como gasto,
    porque não foram executadas.

    Uso típico antes de chamar `avaliar_acao`:
        gasto_dia, gasto_mes = gasto_acumulado(cliente_id)
        decisao = avaliar_acao(solicitacao, gasto_dia, gasto_mes, mudancas_hoje)
    """
    dia = dia or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    mes = mes or dia[:7]

    total_dia = 0.0
    total_mes = 0.0
    for registro in ler_log():
        if registro["cliente_id"] != cliente_id or registro["status"] != "permitida":
            continue
        timestamp_dia = registro["timestamp"][:10]
        if timestamp_dia == dia:
            total_dia += registro["valor"]
        if timestamp_dia[:7] == mes:
            total_mes += registro["valor"]

    return total_dia, total_mes


def contagem_automaticas_hoje(cliente_id: str, dia: str | None = None) -> int:
    """Conta quantas ações do cliente já foram executadas automaticamente hoje (nível
    'automatico' com status 'permitida') — usa hoje (UTC) por padrão.

    Uso típico antes de chamar `avaliar_acao` (ver `mudancas_automaticas_hoje`,
    o parâmetro que trava a velocidade de mudanças automáticas por dia):
        mudancas_hoje = contagem_automaticas_hoje(cliente_id)
        decisao = avaliar_acao(solicitacao, gasto_dia, gasto_mes, mudancas_hoje)
    """
    dia = dia or datetime.now(timezone.utc).strftime("%Y-%m-%d")

    total = 0
    for registro in ler_log():
        if registro["cliente_id"] != cliente_id or registro["status"] != "permitida":
            continue
        if registro.get("nivel_base") != "automatico":
            continue
        if registro["timestamp"][:10] == dia:
            total += 1

    return total
