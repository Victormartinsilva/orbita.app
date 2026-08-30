import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import governance.action_log as action_log
from governance.models import Decisao, NivelAprovacao, SolicitacaoAcao, StatusDecisao


class TestActionLog(unittest.TestCase):
    def setUp(self):
        self._tmpdir = tempfile.TemporaryDirectory()
        self._original_path = action_log.LOG_PATH
        action_log.LOG_PATH = Path(self._tmpdir.name) / "action_log.jsonl"

    def tearDown(self):
        action_log.LOG_PATH = self._original_path
        self._tmpdir.cleanup()

    def test_registrar_e_ler(self):
        solicitacao = SolicitacaoAcao(
            agente="analista-marketing", tipo_acao="gerar_relatorio", motivo="teste",
        )
        decisao = Decisao(
            nivel_base=NivelAprovacao.AUTOMATICO, status=StatusDecisao.PERMITIDA, motivo_decisao="ok",
        )
        action_log.registrar(solicitacao, decisao)
        registros = action_log.ler_log()
        self.assertEqual(len(registros), 1)
        self.assertEqual(registros[0]["agente"], "analista-marketing")
        self.assertEqual(registros[0]["status"], "permitida")

    def test_log_e_append_only_e_cada_linha_e_json_valido(self):
        solicitacao = SolicitacaoAcao(agente="meta-ads", tipo_acao="editar_orcamento", valor=10)
        decisao = Decisao(
            nivel_base=NivelAprovacao.APROVACAO, status=StatusDecisao.PENDENTE_APROVACAO, motivo_decisao="ok",
        )
        action_log.registrar(solicitacao, decisao)
        action_log.registrar(solicitacao, decisao)
        linhas = action_log.LOG_PATH.read_text(encoding="utf-8").strip().split("\n")
        self.assertEqual(len(linhas), 2)
        for linha in linhas:
            json.loads(linha)

    def test_gasto_acumulado_soma_apenas_acoes_permitidas(self):
        solicitacao = SolicitacaoAcao(
            agente="meta-ads", tipo_acao="gerar_relatorio", valor=30, cliente_id="drone-experience",
        )
        permitida = Decisao(
            nivel_base=NivelAprovacao.AUTOMATICO, status=StatusDecisao.PERMITIDA, motivo_decisao="ok",
        )
        pendente = Decisao(
            nivel_base=NivelAprovacao.APROVACAO, status=StatusDecisao.PENDENTE_APROVACAO, motivo_decisao="ok",
        )
        action_log.registrar(solicitacao, permitida)
        action_log.registrar(solicitacao, pendente)  # não deve contar no gasto acumulado

        gasto_dia, gasto_mes = action_log.gasto_acumulado("drone-experience")
        self.assertEqual(gasto_dia, 30)
        self.assertEqual(gasto_mes, 30)

    def test_gasto_acumulado_isola_por_cliente(self):
        solicitacao_a = SolicitacaoAcao(
            agente="meta-ads", tipo_acao="gerar_relatorio", valor=30, cliente_id="drone-experience",
        )
        solicitacao_b = SolicitacaoAcao(
            agente="meta-ads", tipo_acao="gerar_relatorio", valor=999, cliente_id="outro-cliente",
        )
        permitida = Decisao(
            nivel_base=NivelAprovacao.AUTOMATICO, status=StatusDecisao.PERMITIDA, motivo_decisao="ok",
        )
        action_log.registrar(solicitacao_a, permitida)
        action_log.registrar(solicitacao_b, permitida)

        gasto_dia, _ = action_log.gasto_acumulado("drone-experience")
        self.assertEqual(gasto_dia, 30)

    def test_contagem_automaticas_hoje_conta_so_permitidas_automaticas_do_cliente(self):
        solicitacao = SolicitacaoAcao(
            agente="meta-ads", tipo_acao="gerar_relatorio", cliente_id="drone-experience",
        )
        automatica_permitida = Decisao(
            nivel_base=NivelAprovacao.AUTOMATICO, status=StatusDecisao.PERMITIDA, motivo_decisao="ok",
        )
        automatica_bloqueada = Decisao(
            nivel_base=NivelAprovacao.AUTOMATICO, status=StatusDecisao.BLOQUEADA, motivo_decisao="ok",
        )
        aprovacao_pendente = Decisao(
            nivel_base=NivelAprovacao.APROVACAO, status=StatusDecisao.PENDENTE_APROVACAO, motivo_decisao="ok",
        )
        outro_cliente = SolicitacaoAcao(
            agente="meta-ads", tipo_acao="gerar_relatorio", cliente_id="outro-cliente",
        )

        action_log.registrar(solicitacao, automatica_permitida)
        action_log.registrar(solicitacao, automatica_permitida)
        action_log.registrar(solicitacao, automatica_bloqueada)  # não deve contar: não foi executada
        action_log.registrar(solicitacao, aprovacao_pendente)  # não deve contar: não é nível automático
        action_log.registrar(outro_cliente, automatica_permitida)  # não deve contar: outro cliente

        self.assertEqual(action_log.contagem_automaticas_hoje("drone-experience"), 2)


if __name__ == "__main__":
    unittest.main()
