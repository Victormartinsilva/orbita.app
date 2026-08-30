from fastapi import APIRouter

from app.services import metricas

router = APIRouter(prefix="/api", tags=["metricas"])


@router.get("/metricas")
def get_metricas():
    return metricas.resumo()
