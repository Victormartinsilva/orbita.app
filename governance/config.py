"""Carrega a configuração de governança combinando:
- Kernel (config/governance.yaml) — regra do sistema, igual para todos os clientes.
- Client Pack (client_packs/<cliente_id>/metas.yaml) — números do negócio, um por cliente.

Ver docs/08-expansao-multicliente.md para a lógica de separação Kernel/Client Pack.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
KERNEL_CONFIG = RAIZ / "config" / "governance.yaml"
CLIENT_PACKS_DIR = RAIZ / "client_packs"


@dataclass
class ConfigGovernanca:
    niveis_por_tipo_acao: dict
    limite_mudancas_automaticas_por_dia: int
    teto_gasto_diario: float
    teto_gasto_mensal: float
    moeda: str


def carregar_config(cliente_id: str = "drone-experience") -> ConfigGovernanca:
    """Lê e mescla Kernel + Client Pack. Levanta FileNotFoundError com mensagem clara
    se algum dos dois arquivos não existir — falha explícita é melhor que assumir
    um teto default silencioso quando dinheiro real está em jogo."""
    if not KERNEL_CONFIG.exists():
        raise FileNotFoundError(f"Configuração do Kernel não encontrada: {KERNEL_CONFIG}")
    kernel = yaml.safe_load(KERNEL_CONFIG.read_text(encoding="utf-8")) or {}

    metas_path = CLIENT_PACKS_DIR / cliente_id / "metas.yaml"
    if not metas_path.exists():
        raise FileNotFoundError(
            f"Client Pack de metas não encontrado para '{cliente_id}': {metas_path}"
        )
    metas = yaml.safe_load(metas_path.read_text(encoding="utf-8")) or {}

    for campo in ("teto_gasto_diario", "teto_gasto_mensal"):
        if campo not in metas:
            raise KeyError(f"'{campo}' ausente em {metas_path} — teto financeiro é obrigatório.")

    return ConfigGovernanca(
        niveis_por_tipo_acao=kernel.get("niveis_por_tipo_acao", {}),
        limite_mudancas_automaticas_por_dia=int(kernel.get("limite_mudancas_automaticas_por_dia", 0)),
        teto_gasto_diario=float(metas["teto_gasto_diario"]),
        teto_gasto_mensal=float(metas["teto_gasto_mensal"]),
        moeda=metas.get("moeda", "BRL"),
    )
