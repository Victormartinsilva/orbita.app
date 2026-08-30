"""Aplicação real do Marketing AI DroneExperience.marketing — console Órbita.

Roda a partir da raiz do projeto:

    pip install -r app/requirements.txt
    uvicorn app.main:app --reload

Abra http://127.0.0.1:8000
"""
from __future__ import annotations

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))  # permite `from governance import ...` a partir da raiz do projeto

from dotenv import load_dotenv

load_dotenv(RAIZ / "config" / ".env")  # mesmo local indicado em config/.env.example

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routers import conselho, governanca, metricas, portfolio

app = FastAPI(title="Órbita — Marketing AI DroneExperience.marketing")

app.include_router(portfolio.router)
app.include_router(governanca.router)
app.include_router(conselho.router)
app.include_router(metricas.router)

# /design serve design/tokens.css direto da fonte única (design/) — sem duplicar tokens
# como aconteceu no protótipo estático. Precisa ser montado ANTES do "/" (mais específico primeiro).
app.mount("/design", StaticFiles(directory=RAIZ / "design"), name="design")
app.mount("/", StaticFiles(directory=RAIZ / "app" / "static", html=True), name="static")
