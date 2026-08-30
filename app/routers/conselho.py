from fastapi import APIRouter
from pydantic import BaseModel

from app.services import conselho

router = APIRouter(prefix="/api", tags=["conselho"])


class PerguntaIn(BaseModel):
    pergunta: str


@router.post("/conselho")
def post_conselho(payload: PerguntaIn):
    pergunta = payload.pergunta.strip()
    if not pergunta:
        return {"pergunta": "", "mock": True, "relatorios": [], "veredicto": None}
    return conselho.perguntar(pergunta)
