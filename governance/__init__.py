"""Camada de governança técnica do Marketing AI DroneExperience.marketing.

Este pacote é a resposta de código à revisão do projeto: o sistema de aprovação em
3 níveis e os tetos de gasto (docs/04-kpis-e-seguranca.md) deixam de existir só como
regra de prompt e passam a ser aplicados por uma função determinística e testada
(ver `guardrail.avaliar_acao`), com trilha de auditoria append-only (`action_log`).

Uso típico:

    from governance import (
        SolicitacaoAcao, avaliar_acao, registrar, gasto_acumulado, contagem_automaticas_hoje,
    )

    solicitacao = SolicitacaoAcao(
        agente="meta-ads",
        tipo_acao="editar_orcamento",
        valor=200.0,
        motivo="Escalar campanha vencedora (Vídeo 07)",
        dado_origem="CPA R$14,20 nos últimos 7 dias, abaixo do teto de R$16,04",
    )
    gasto_dia, gasto_mes = gasto_acumulado(solicitacao.cliente_id)
    mudancas_hoje = contagem_automaticas_hoje(solicitacao.cliente_id)
    decisao = avaliar_acao(solicitacao, gasto_dia, gasto_mes, mudancas_hoje)
    registrar(solicitacao, decisao)

    if decisao.status.value == "permitida":
        ...  # só aqui a ação de fato seria executada contra a API do canal
"""
from .action_log import LOCK, contagem_automaticas_hoje, gasto_acumulado, ler_log, registrar
from .config import ConfigGovernanca, carregar_config
from .guardrail import avaliar_acao
from .models import Decisao, NivelAprovacao, SolicitacaoAcao, StatusDecisao

__all__ = [
    "ConfigGovernanca",
    "carregar_config",
    "avaliar_acao",
    "Decisao",
    "NivelAprovacao",
    "SolicitacaoAcao",
    "StatusDecisao",
    "registrar",
    "ler_log",
    "gasto_acumulado",
    "contagem_automaticas_hoje",
    "LOCK",
]
