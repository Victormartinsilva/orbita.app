from fastapi import APIRouter, HTTPException

from app.services import portfolio

router = APIRouter(prefix="/api", tags=["portfolio"])


@router.get("/portfolio")
def get_portfolio():
    return {"clientes": portfolio.listar_clientes()}


@router.get("/portfolio/{cliente_id}")
def get_cliente(cliente_id: str):
    cliente = portfolio.obter_cliente(cliente_id)
    if cliente is None:
        raise HTTPException(status_code=404, detail=f"Cliente '{cliente_id}' não encontrado.")
    return cliente
