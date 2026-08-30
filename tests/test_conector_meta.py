import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from connectors import meta


class TestConectorMetaSemCredenciais(unittest.TestCase):
    """Sem credenciais configuradas, o conector nunca deve inventar dado nem lançar exceção —
    regra 8 do projeto: dado insuficiente se declara, nunca se inventa."""

    @patch.dict("os.environ", {}, clear=True)
    def test_insights_pagina_sem_credenciais(self):
        resultado = meta.insights_pagina()
        self.assertFalse(resultado["disponivel"])
        self.assertIn("motivo", resultado)

    @patch.dict("os.environ", {}, clear=True)
    def test_insights_instagram_sem_credenciais(self):
        resultado = meta.insights_instagram()
        self.assertFalse(resultado["disponivel"])
        self.assertIn("motivo", resultado)

    @patch.dict("os.environ", {}, clear=True)
    def test_insights_conta_de_anuncios_sem_credenciais(self):
        resultado = meta.insights_conta_de_anuncios()
        self.assertFalse(resultado["disponivel"])
        self.assertIn("motivo", resultado)

    @patch.dict("os.environ", {}, clear=True)
    def test_resumo_conta_sem_credenciais_nao_lanca_excecao(self):
        resumo = meta.resumo_conta()
        self.assertFalse(resumo["pagina"]["disponivel"])
        self.assertFalse(resumo["instagram"]["disponivel"])
        self.assertFalse(resumo["meta_ads"]["disponivel"])

    @patch.dict("os.environ", {"META_ACCESS_TOKEN": "token-de-teste"}, clear=True)
    def test_insights_pagina_com_token_mas_sem_page_id(self):
        # Token sozinho não basta — falta o ID do recurso específico.
        resultado = meta.insights_pagina()
        self.assertFalse(resultado["disponivel"])


if __name__ == "__main__":
    unittest.main()
