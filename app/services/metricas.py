"""Métricas agregadas para a interface (badges e sparkline da sidebar).

Tudo aqui é derivado do log real de governança (`data/action_log.jsonl`) — nenhum número é
ilustrativo. Enquanto nenhuma ação real foi avaliada, os valores voltam zerados/vazios, não um
exemplo bonito. Isso é intencional: mesma regra 8 do projeto (dado insuficiente se declara,
nunca se inventa).
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime, timedelta, timezone

from governance import ler_log

# Tipos de ação que representam uma campanha sendo criada/ajustada — ver config/governance.yaml.
TIPOS_DE_CAMPANHA = {"criar_campanha", "editar_orcamento"}

DIAS_SPARKLINE = 7


def resumo() -> dict:
    registros = ler_log()

    aprovacoes_pendentes = sum(1 for r in registros if r["status"] == "pendente_aprovacao")
    acoes_totais = len(registros)
    campanhas_em_orbita = sum(
        1
        for r in registros
        if r["tipo_acao"] in TIPOS_DE_CAMPANHA and r["status"] in ("permitida", "pendente_aprovacao")
    )

    hoje = datetime.now(timezone.utc).date()
    contagem_por_dia = Counter(r["timestamp"][:10] for r in registros)
    serie_7_dias = [
        contagem_por_dia.get(str(hoje - timedelta(days=i)), 0)
        for i in range(DIAS_SPARKLINE - 1, -1, -1)
    ]

    return {
        "aprovacoes_pendentes": aprovacoes_pendentes,
        "acoes_totais": acoes_totais,
        "campanhas_em_orbita": campanhas_em_orbita,
        "serie_7_dias": serie_7_dias,
    }
