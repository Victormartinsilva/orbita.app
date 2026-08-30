"""Conector Meta Graph API — leitura de Página do Facebook, Instagram comercial e Meta Ads.

Escopo desta fase (Fase 1, `docs/03-roadmap-fases.md`): SOMENTE LEITURA — extração de
métricas para diagnóstico e baseline. Nenhuma função aqui cria, edita ou pausa campanha.

Credenciais (ver `config/.env.example` e `docs/05-conexao-apis-passo-a-passo.md`, Parte A):
    META_ACCESS_TOKEN    — obrigatório para qualquer chamada
    META_PAGE_ID         — obrigatório para insights_pagina()
    META_IG_BUSINESS_ID  — obrigatório para insights_instagram()
    META_AD_ACCOUNT_ID   — obrigatório para insights_conta_de_anuncios() (formato "act_<ID>")

Sem a credencial necessária, ou se a chamada falhar, a função retorna
`{"disponivel": False, "motivo": "..."}` em vez de inventar número (regra 8 do projeto) —
nunca lança exceção para quem chama (`app/services/portfolio.py`, agentes via Claude Code).

Aviso (mesmo do docs/05): nomes de métrica da Graph API mudam com frequência. Confirme os
nomes vigentes em developers.facebook.com/docs/graph-api antes de confiar cegamente na
lista abaixo — isto não é uma garantia de compatibilidade futura, é o conjunto que existia
no momento em que este conector foi escrito.
"""
from __future__ import annotations

import os
from datetime import date, timedelta

import requests

GRAPH_API_VERSION = "v21.0"
GRAPH_API_BASE = f"https://graph.facebook.com/{GRAPH_API_VERSION}"
TIMEOUT_S = 20

METRICAS_PAGINA = ["page_impressions", "page_engaged_users"]
METRICAS_INSTAGRAM = ["reach", "profile_views"]
CAMPOS_ANUNCIOS = "spend,impressions,clicks,cpm,cpc,ctr,actions"


class MetaApiError(Exception):
    """Erro retornado pela Graph API (token inválido/expirado, permissão faltando, etc.)."""


def _var_preenchida(nome: str) -> str | None:
    """Lê uma variável de ambiente e descarta se ainda for o placeholder não preenchido do
    config/.env.example (ex.: "<seu_meta_access_token>") — sem isso, o conector tentaria
    chamar a Graph API de verdade com o texto do template e só falharia lá na frente."""
    valor = os.environ.get(nome)
    if not valor or valor.startswith("<"):
        return None
    return valor


def _chamar_graph_api(caminho: str, params: dict, token: str) -> dict:
    params = {**params, "access_token": token}
    resposta = requests.get(f"{GRAPH_API_BASE}/{caminho}", params=params, timeout=TIMEOUT_S)
    corpo = resposta.json()
    if resposta.status_code != 200 or "error" in corpo:
        erro = corpo.get("error", {})
        raise MetaApiError(erro.get("message") or f"HTTP {resposta.status_code}")
    return corpo


def _sem_dado(motivo: str) -> dict:
    return {"disponivel": False, "motivo": motivo}


def _intervalo_dias(dias: int) -> tuple[str, str]:
    fim = date.today()
    inicio = fim - timedelta(days=dias)
    return inicio.isoformat(), fim.isoformat()


def insights_pagina(dias: int = 30) -> dict:
    """Métricas de engajamento da Página do Facebook. Requer META_PAGE_ID + META_ACCESS_TOKEN."""
    token = _var_preenchida("META_ACCESS_TOKEN")
    page_id = _var_preenchida("META_PAGE_ID")
    if not token or not page_id:
        return _sem_dado(
            "META_ACCESS_TOKEN e/ou META_PAGE_ID não configurados — "
            "ver config/.env.example e docs/05-conexao-apis-passo-a-passo.md."
        )

    inicio, fim = _intervalo_dias(dias)
    try:
        corpo = _chamar_graph_api(f"{page_id}/insights", {
            "metric": ",".join(METRICAS_PAGINA),
            "period": "day",
            "since": inicio,
            "until": fim,
        }, token)
    except (MetaApiError, requests.RequestException) as erro:
        return _sem_dado(f"Erro ao consultar a Graph API (Página do Facebook): {erro}")

    return {"disponivel": True, "periodo": {"desde": inicio, "ate": fim}, "dados": corpo.get("data", [])}


def insights_instagram(dias: int = 30) -> dict:
    """Métricas da conta comercial do Instagram. Requer META_IG_BUSINESS_ID + META_ACCESS_TOKEN."""
    token = _var_preenchida("META_ACCESS_TOKEN")
    ig_id = _var_preenchida("META_IG_BUSINESS_ID")
    if not token or not ig_id:
        return _sem_dado(
            "META_ACCESS_TOKEN e/ou META_IG_BUSINESS_ID não configurados — "
            "ver config/.env.example e docs/05-conexao-apis-passo-a-passo.md."
        )

    inicio, fim = _intervalo_dias(dias)
    try:
        corpo = _chamar_graph_api(f"{ig_id}/insights", {
            "metric": ",".join(METRICAS_INSTAGRAM),
            "period": "day",
            "since": inicio,
            "until": fim,
        }, token)
    except (MetaApiError, requests.RequestException) as erro:
        return _sem_dado(f"Erro ao consultar a Graph API (Instagram): {erro}")

    return {"disponivel": True, "periodo": {"desde": inicio, "ate": fim}, "dados": corpo.get("data", [])}


def insights_conta_de_anuncios(dias: int = 30) -> dict:
    """Métricas agregadas da conta Meta Ads. Requer META_AD_ACCOUNT_ID + META_ACCESS_TOKEN."""
    token = _var_preenchida("META_ACCESS_TOKEN")
    conta_id = _var_preenchida("META_AD_ACCOUNT_ID")
    if not token or not conta_id:
        return _sem_dado(
            "META_ACCESS_TOKEN e/ou META_AD_ACCOUNT_ID não configurados — "
            "ver config/.env.example e docs/05-conexao-apis-passo-a-passo.md."
        )

    inicio, fim = _intervalo_dias(dias)
    try:
        corpo = _chamar_graph_api(f"{conta_id}/insights", {
            "fields": CAMPOS_ANUNCIOS,
            "time_range": f'{{"since":"{inicio}","until":"{fim}"}}',
        }, token)
    except (MetaApiError, requests.RequestException) as erro:
        return _sem_dado(f"Erro ao consultar a Graph API (Meta Ads): {erro}")

    linhas = corpo.get("data", [])
    return {
        "disponivel": True,
        "periodo": {"desde": inicio, "ate": fim},
        "dados": linhas[0] if linhas else {},
    }


def resumo_conta(dias: int = 30) -> dict:
    """Visão combinada das três fontes Meta — usada por app/services/portfolio.py."""
    return {
        "pagina": insights_pagina(dias),
        "instagram": insights_instagram(dias),
        "meta_ads": insights_conta_de_anuncios(dias),
    }
