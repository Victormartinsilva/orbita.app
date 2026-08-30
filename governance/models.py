"""Modelos de dados do sistema de governança (Kernel).

Ver docs/04-kpis-e-seguranca.md para a definição normativa dos 3 níveis de aprovação.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class NivelAprovacao(str, Enum):
    AUTOMATICO = "automatico"
    APROVACAO = "aprovacao"
    OBRIGATORIO_APROVAR = "obrigatorio_aprovar"


class StatusDecisao(str, Enum):
    PERMITIDA = "permitida"                     # executa sem intervenção humana
    PENDENTE_APROVACAO = "pendente_aprovacao"    # aguarda humano antes de executar
    BLOQUEADA = "bloqueada"                      # não executa nesta condição, ponto final


@dataclass
class SolicitacaoAcao:
    """Uma ação que um agente (analista-marketing, meta-ads, etc.) propõe executar."""

    agente: str
    tipo_acao: str
    valor: float = 0.0
    motivo: str = ""
    dado_origem: str = ""
    cliente_id: str = "drone-experience"


@dataclass
class Decisao:
    """O veredicto do guardrail para uma SolicitacaoAcao."""

    nivel_base: NivelAprovacao
    status: StatusDecisao
    motivo_decisao: str
    tetos_considerados: dict = field(default_factory=dict)
