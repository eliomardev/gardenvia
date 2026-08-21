from decimal import Decimal

from pydantic import BaseModel, Field


class OportunidadeCreate(BaseModel):
    titulo: str = Field(min_length=3, max_length=150)
    descricao: str | None = None
    tipo_imovel: str = Field(min_length=2, max_length=50)
    preco: Decimal = Field(gt=0)
    endereco: str = Field(min_length=5, max_length=255)
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)


class OportunidadeResponse(OportunidadeCreate):
    id: int