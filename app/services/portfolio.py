"""Serviço de portfólio de clientes.

O que é real: identidade do cliente (`client_packs/<id>/cliente.yaml`), tetos/metas
(`client_packs/<id>/metas.yaml`) — os mesmos arquivos que `governance/` usa de verdade — e,
quando `META_ACCESS_TOKEN` estiver configurado, desempenho real via `connectors/meta.py`
(Fase 1, somente leitura).

Enquanto nenhuma credencial de Meta/Google estiver conectada (ver docs/05, docs/06), o
campo `desempenho` vem marcado `disponivel: false` com o motivo — nunca um número
inventado, como manda a regra 8 do projeto.

Limitação atual: as credenciais são globais (variáveis de ambiente), não por cliente — hoje
só há um cliente real (drone-experience), então isso não é um problema ainda. Ver
docs/08-expansao-multicliente.md para o desenho de credencial por Client Pack quando um
segundo cliente existir.
"""
from __future__ import annotations

from pathlib import Path

import yaml

from connectors import meta

RAIZ = Path(__file__).resolve().parent.parent.parent
CLIENT_PACKS_DIR = RAIZ / "client_packs"


def _desempenho() -> dict:
    """`disponivel` no topo reflete se AO MENOS UMA fonte Meta está de fato conectada — o
    detalhe de cada fonte (pagina/instagram/meta_ads) vem aninhado para quando o frontend
    for renderizar métricas reais (hoje só usa este campo para decidir "sem dado" vs não)."""
    resumo = meta.resumo_conta()
    conectado = any(fonte.get("disponivel") for fonte in resumo.values())
    if not conectado:
        return {
            "disponivel": False,
            "motivo": "Nenhuma credencial de Meta/Google conectada ainda (ver docs/05-conexao-apis-passo-a-passo.md).",
        }
    return {"disponivel": True, **resumo}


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
            "desempenho": _desempenho(),
        })

    return clientes


def obter_cliente(cliente_id: str) -> dict | None:
    for cliente in listar_clientes():
        if cliente["cliente_id"] == cliente_id:
            return cliente
    return None
