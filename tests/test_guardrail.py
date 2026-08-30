import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from governance.config import ConfigGovernanca, carregar_config
from governance.guardrail import avaliar_acao
from governance.models import SolicitacaoAcao, StatusDecisao


def config_teste() -> ConfigGovernanca:
    return ConfigGovernanca(
        niveis_por_tipo_acao={
            "gerar_relatorio": "automatico",
            "editar_orcamento": "aprovacao",
            "exclusao": "obrigatorio_aprovar",
        },
        limite_mudancas_automaticas_por_dia=2,
        teto_gasto_diario=100.0,
        teto_gasto_mensal=3000.0,
        moeda="BRL",
    )


class TestGuardrail(unittest.TestCase):
    def test_acao_automatica_dentro_do_teto_e_permitida(self):
        solicitacao = SolicitacaoAcao(agente="analista-marketing", tipo_acao="gerar_relatorio")
        decisao = avaliar_acao(solicitacao, 0, 0, 0, config=config_teste())
        self.assertEqual(decisao.status, StatusDecisao.PERMITIDA)

    def test_acao_de_aprovacao_fica_pendente(self):
        solicitacao = SolicitacaoAcao(agente="meta-ads", tipo_acao="editar_orcamento", valor=50)
        decisao = avaliar_acao(solicitacao, 0, 0, 0, config=config_teste())
        self.assertEqual(decisao.status, StatusDecisao.PENDENTE_APROVACAO)

    def test_obrigatorio_aprovar_e_sempre_bloqueada(self):
        solicitacao = SolicitacaoAcao(agente="diretor-cmo", tipo_acao="exclusao")
        decisao = avaliar_acao(solicitacao, 0, 0, 0, config=config_teste())
        self.assertEqual(decisao.status, StatusDecisao.BLOQUEADA)

    def test_tipo_de_acao_desconhecido_e_fail_safe_bloqueada(self):
        solicitacao = SolicitacaoAcao(agente="google-ads", tipo_acao="acao_inventada_pelo_agente")
        decisao = avaliar_acao(solicitacao, 0, 0, 0, config=config_teste())
        self.assertEqual(decisao.status, StatusDecisao.BLOQUEADA)

    def test_estouro_de_teto_diario_bloqueia_mesmo_acao_automatica(self):
        solicitacao = SolicitacaoAcao(agente="analista-marketing", tipo_acao="gerar_relatorio", valor=150)
        decisao = avaliar_acao(solicitacao, 0, 0, 0, config=config_teste())
        self.assertEqual(decisao.status, StatusDecisao.BLOQUEADA)
        self.assertIn("teto de gasto diário", decisao.motivo_decisao)

    def test_estouro_de_teto_mensal_bloqueia(self):
        solicitacao = SolicitacaoAcao(agente="meta-ads", tipo_acao="gerar_relatorio", valor=50)
        decisao = avaliar_acao(
            solicitacao, gasto_acumulado_hoje=0, gasto_acumulado_mes=2980,
            mudancas_automaticas_hoje=0, config=config_teste(),
        )
        self.assertEqual(decisao.status, StatusDecisao.BLOQUEADA)
        self.assertIn("teto de gasto mensal", decisao.motivo_decisao)

    def test_limite_de_mudancas_automaticas_do_dia_exige_aprovacao(self):
        solicitacao = SolicitacaoAcao(agente="meta-ads", tipo_acao="gerar_relatorio")
        decisao = avaliar_acao(
            solicitacao, gasto_acumulado_hoje=0, gasto_acumulado_mes=0,
            mudancas_automaticas_hoje=2, config=config_teste(),
        )
        self.assertEqual(decisao.status, StatusDecisao.PENDENTE_APROVACAO)

    def test_valor_negativo_e_fail_safe_bloqueada(self):
        # Uma ação com valor negativo não pode ser usada para "reduzir" artificialmente o
        # gasto acumulado registrado e assim abrir espaço de teto para uma ação futura.
        solicitacao = SolicitacaoAcao(agente="meta-ads", tipo_acao="gerar_relatorio", valor=-500)
        decisao = avaliar_acao(solicitacao, 0, 0, 0, config=config_teste())
        self.assertEqual(decisao.status, StatusDecisao.BLOQUEADA)

    def test_config_real_do_projeto_carrega_sem_erro(self):
        config = carregar_config("drone-experience")
        self.assertGreater(config.teto_gasto_diario, 0)
        self.assertGreater(config.teto_gasto_mensal, 0)
        self.assertIn("gerar_relatorio", config.niveis_por_tipo_acao)
        self.assertEqual(config.niveis_por_tipo_acao["exclusao"], "obrigatorio_aprovar")


if __name__ == "__main__":
    unittest.main()
