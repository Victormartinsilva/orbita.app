"""Serviço de portfólio de clientes.

O que é real: identidade do cliente (`client_packs/<id>/cliente.yaml`) e tetos/metas
(`client_packs/<id>/metas.yaml`) — os mesmos arquivos que `governance/` usa de verdade.

O que ainda NÃO é real: gasto executado, leads, conversões, CPA observado — nenhuma
credencial de Meta/Google está conectada ainda (ver docs/05, docs/06). Em vez de inventar
números, esses campos vêm marcados `disponivel: false` para o frontend renderizar um
estado explícito de "sem dado real ainda", como manda a regra 8 do projeto.
"""
from __future__ import annotations

from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent.parent
CLIENT_PACKS_DIR = RAIZ / "client_packs"


def listar_clientes() -> list[dict]:
    clientes = []
    if not CLIENT_PACKS_DIR.exists():
        return clientes

    for pasta in sorted(CLIENT_PACKS_DIR.iterdir()):
        if not pasta.is_dir():
            continue
        cliente_path = pasta / "cliente.yaml"
        metas_path = pasta / "metas.yaml"
        if not cliente_path.exists() or not metas_path.exists():
            continue

        cliente = yaml.safe_load(cliente_path.read_text(encoding="utf-8")) or {}
        metas = yaml.safe_load(metas_path.read_text(encoding="utf-8")) or {}

        clientes.append({
            "cliente_id": cliente.get("cliente_id", pasta.name),
            "nome": cliente.get("nome", pasta.name),
            "nicho": cliente.get("nicho"),
            "teto_gasto_diario": metas.get("teto_gasto_diario"),
            "teto_gasto_mensal": metas.get("teto_gasto_mensal"),
            "moeda": metas.get("moeda", "BRL"),
            "cpl_maximo_aceitavel": metas.get("cpl_maximo_aceitavel"),
            "roas_minimo": metas.get("roas_minimo"),
            "desempenho": {
                "disponivel": False,
                "motivo": "Nenhuma credencial de Meta/Google conectada ainda (ver docs/05-conexao-apis-passo-a-passo.md).",
            },
        })

    return clientes


def obter_cliente(cliente_id: str) -> dict | None:
    for cliente in listar_clientes():
        if cliente["cliente_id"] == cliente_id:
            return cliente
    return None
