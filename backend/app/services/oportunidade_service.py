from app.repositories.oportunidade_repository import (
    create_oportunidade,
    list_oportunidades,
)
from app.schemas.oportunidade import OportunidadeCreate


def criar_oportunidade(data: OportunidadeCreate) -> dict:
    return create_oportunidade(data)


def listar_oportunidades() -> list[dict]:
    return list_oportunidades()