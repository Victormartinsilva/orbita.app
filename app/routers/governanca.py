"""Endpoints que expõem o módulo `governance/` de verdade — não é mock.

Toda decisão aqui passa por `governance.avaliar_acao()` (o mesmo guardrail testado em
`tests/test_guardrail.py`) e é gravada em `data/action_log.jsonl` via `governance.registrar()`.
"""
from __future__ import annotations

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from governance import (
    LOCK,
    SolicitacaoAcao,
    avaliar_acao,
    contagem_automaticas_hoje,
    gasto_acumulado,
    ler_log,
    registrar,
)

router = APIRouter(prefix="/api", tags=["governanca"])


class SolicitacaoAcaoIn(BaseModel):
    agente: str
    tipo_acao: str
    valor: float = Field(default=0.0, ge=0)
    motivo: str = ""
    dado_origem: str = ""
    cliente_id: str = Field(default="drone-experience")


@router.post("/avaliar-acao")
def post_avaliar_acao(payload: SolicitacaoAcaoIn):
    solicitacao = SolicitacaoAcao(
        agente=payload.agente,
        tipo_acao=payload.tipo_acao,
        valor=payload.valor,
        motivo=payload.motivo,
        dado_origem=payload.dado_origem,
        cliente_id=payload.cliente_id,
    )
    try:
        # LOCK serializa ler -> decidir -> gravar: sem isso, duas requisições
        # concorrentes poderiam ler o mesmo gasto_acumulado, ambas passar no teto
        # e só então gravar, furando o teto do Client Pack em conjunto.
        with LOCK:
            gasto_dia, gasto_mes = gasto_acumulado(solicitacao.cliente_id)
            mudancas_hoje = contagem_automaticas_hoje(solicitacao.cliente_id)
            decisao = avaliar_acao(solicitacao, gasto_dia, gasto_mes, mudancas_hoje)
            registro = registrar(solicitacao, decisao)
    except FileNotFoundError as erro:
        raise HTTPException(status_code=422, detail=str(erro)) from erro

    return registro


@router.get("/aprovacoes")
def get_aprovacoes(cliente_id: str | None = None):
    """Fila de ações que ainda aguardam aprovação humana (status pendente_aprovacao)."""
    registros = [
        r for r in ler_log()
        if r["status"] == "pendente_aprovacao" and (cliente_id is None or r["cliente_id"] == cliente_id)
    ]
    return {"pendentes": registros}


@router.get("/auditoria")
def get_auditoria(cliente_id: str | None = None):
    """Trilha de auditoria completa — toda ação já avaliada, qualquer status."""
    registros = [r for r in ler_log() if cliente_id is None or r["cliente_id"] == cliente_id]
    registros.sort(key=lambda r: r["timestamp"], reverse=True)
    return {"registros": registros}
