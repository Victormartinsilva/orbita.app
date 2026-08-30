"""Guardrail: decide, de forma determinística e testável, se uma ação proposta por
um agente pode ser executada sem intervenção humana.

Por que este módulo existe: o sistema de aprovação em 3 níveis (docs/04-kpis-e-seguranca.md)
não pode viver só como instrução dentro de um prompt — isso é uma promessa, não uma trava.
Uma revisão do projeto encontrou um agente (`diretor-cmo`) que, por bug de prompt, chegou a
se dar autoridade para dispensar aprovação humana. Este módulo é a resposta técnica a esse
risco: nenhuma ação é executada de fato sem passar por `avaliar_acao()` primeiro, e a decisão
aqui não depende de nenhum modelo de linguagem se lembrar da própria regra.

Nenhuma chamada real à Meta/Google Ads acontece aqui. Este módulo só decide
PERMITIDA / PENDENTE_APROVACAO / BLOQUEADA — a execução de fato (fora de escopo deste
módulo) só pode prosseguir quando o retorno for PERMITIDA.
"""
from __future__ import annotations

from .config import ConfigGovernanca, carregar_config
from .models import Decisao, NivelAprovacao, SolicitacaoAcao, StatusDecisao


def avaliar_acao(
    solicitacao: SolicitacaoAcao,
    gasto_acumulado_hoje: float,
    gasto_acumulado_mes: float,
    mudancas_automaticas_hoje: int,
    config: ConfigGovernanca | None = None,
) -> Decisao:
    """Avalia uma ação proposta contra as regras do Kernel + os tetos do Client Pack.

    Ordem de avaliação (a primeira regra que bater decide o resultado):
    1. Valor negativo -> BLOQUEADA (fail-safe: uma ação não pode reduzir artificialmente
       o gasto acumulado registrado — isso furaria o teto de uma ação futura).
    2. Tipo de ação não mapeado em config/governance.yaml -> BLOQUEADA (fail-safe:
       o sistema nunca assume um nível para um tipo de ação que não conhece).
    3. Nível base "obrigatorio_aprovar" -> sempre BLOQUEADA para execução automática,
       em qualquer fase do projeto, inclusive Autopilot com guardrails (docs/04, seção 3).
    4. A ação estouraria o teto de gasto diário ou mensal do Client Pack -> BLOQUEADA,
       independente do nível base — um teto não pode ser furado por uma ação "automática".
    5. Limite de mudanças automáticas do dia já atingido -> a ação vira PENDENTE_APROVACAO
       (não trava o negócio, só exige revisão humana a partir desse ponto).
    6. Nível base "aprovacao" -> PENDENTE_APROVACAO.
    7. Nível base "automatico" e nenhuma trava acima acionada -> PERMITIDA.
    """
    config = config or carregar_config(solicitacao.cliente_id)

    if solicitacao.valor < 0:
        return Decisao(
            nivel_base=NivelAprovacao.OBRIGATORIO_APROVAR,
            status=StatusDecisao.BLOQUEADA,
            motivo_decisao=(
                f"Valor da ação ({solicitacao.valor}) é negativo — fail-safe: uma ação não "
                f"pode reduzir o gasto acumulado registrado para o cliente."
            ),
        )

    nivel_str = config.niveis_por_tipo_acao.get(solicitacao.tipo_acao)
    if nivel_str is None:
        return Decisao(
            nivel_base=NivelAprovacao.OBRIGATORIO_APROVAR,
            status=StatusDecisao.BLOQUEADA,
            motivo_decisao=(
                f"Tipo de ação '{solicitacao.tipo_acao}' não está mapeado em "
                f"config/governance.yaml — fail-safe: tratado como alto risco."
            ),
        )

    nivel_base = NivelAprovacao(nivel_str)

    if nivel_base is NivelAprovacao.OBRIGATORIO_APROVAR:
        return Decisao(
            nivel_base=nivel_base,
            status=StatusDecisao.BLOQUEADA,
            motivo_decisao="Nível 'Obrigatório aprovar' nunca executa sem aprovação humana explícita.",
        )

    projecao_dia = gasto_acumulado_hoje + solicitacao.valor
    if projecao_dia > config.teto_gasto_diario:
        return Decisao(
            nivel_base=nivel_base,
            status=StatusDecisao.BLOQUEADA,
            motivo_decisao=(
                f"Ação estouraria o teto de gasto diário "
                f"({projecao_dia:.2f} > {config.teto_gasto_diario:.2f} {config.moeda})."
            ),
            tetos_considerados={"teto_gasto_diario": config.teto_gasto_diario, "projecao_dia": projecao_dia},
        )

    projecao_mes = gasto_acumulado_mes + solicitacao.valor
    if projecao_mes > config.teto_gasto_mensal:
        return Decisao(
            nivel_base=nivel_base,
            status=StatusDecisao.BLOQUEADA,
            motivo_decisao=(
                f"Ação estouraria o teto de gasto mensal "
                f"({projecao_mes:.2f} > {config.teto_gasto_mensal:.2f} {config.moeda})."
            ),
            tetos_considerados={"teto_gasto_mensal": config.teto_gasto_mensal, "projecao_mes": projecao_mes},
        )

    if (
        nivel_base is NivelAprovacao.AUTOMATICO
        and mudancas_automaticas_hoje >= config.limite_mudancas_automaticas_por_dia
    ):
        return Decisao(
            nivel_base=nivel_base,
            status=StatusDecisao.PENDENTE_APROVACAO,
            motivo_decisao=(
                f"Limite de {config.limite_mudancas_automaticas_por_dia} mudanças automáticas/dia "
                f"atingido — a partir de agora, ações do dia exigem revisão humana."
            ),
        )

    if nivel_base is NivelAprovacao.APROVACAO:
        return Decisao(
            nivel_base=nivel_base,
            status=StatusDecisao.PENDENTE_APROVACAO,
            motivo_decisao="Nível 'Aprovação' sempre exige revisão humana antes de executar.",
        )

    return Decisao(
        nivel_base=nivel_base,
        status=StatusDecisao.PERMITIDA,
        motivo_decisao="Ação automática, dentro de todas as regras e tetos vigentes.",
    )
