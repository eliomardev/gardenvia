from fastapi import APIRouter, status

from app.schemas.oportunidade import (
    OportunidadeCreate,
    OportunidadeResponse,
)
from app.services.oportunidade_service import (
    criar_oportunidade,
    listar_oportunidades,
)


router = APIRouter(
    prefix="/oportunidades",
    tags=["Oportunidades"],
)


@router.post(
    "",
    response_model=OportunidadeResponse,
    status_code=status.HTTP_201_CREATED,
)
def create(data: OportunidadeCreate):
    return criar_oportunidade(data)


@router.get(
    "",
    response_model=list[OportunidadeResponse],
)
def list_all():
    return listar_oportunidades()