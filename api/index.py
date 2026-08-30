"""Ponto de entrada da função serverless da Vercel — reexporta o app real de app/main.py.

A Vercel só reconhece funções dentro de api/, então este arquivo existe apenas para
apontar para app/main.py (fonte de verdade do FastAPI). Nenhuma lógica mora aqui.
"""
from __future__ import annotations

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from app.main import app  # noqa: E402
