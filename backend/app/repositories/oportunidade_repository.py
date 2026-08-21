from app.core.database import get_connection
from app.schemas.oportunidade import OportunidadeCreate


def create_oportunidade(data: OportunidadeCreate) -> dict:
    query = """
        INSERT INTO oportunidades (
            titulo,
            descricao,
            tipo_imovel,
            preco,
            endereco,
            latitude,
            longitude,
            localizacao
        )
        VALUES (
            %(titulo)s,
            %(descricao)s,
            %(tipo_imovel)s,
            %(preco)s,
            %(endereco)s,
            %(latitude)s,
            %(longitude)s,
            ST_SetSRID(
                ST_MakePoint(%(longitude)s, %(latitude)s),
                4326
            )
        )
        RETURNING
            id,
            titulo,
            descricao,
            tipo_imovel,
            preco,
            endereco,
            latitude,
            longitude;
    """

    params = data.model_dump()

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query, params)

            row = cursor.fetchone()

            columns = [
                "id",
                "titulo",
                "descricao",
                "tipo_imovel",
                "preco",
                "endereco",
                "latitude",
                "longitude",
            ]

            return dict(zip(columns, row))


def list_oportunidades() -> list[dict]:
    query = """
        SELECT
            id,
            titulo,
            descricao,
            tipo_imovel,
            preco,
            endereco,
            latitude,
            longitude
        FROM oportunidades
        ORDER BY id DESC;
    """

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query)

            rows = cursor.fetchall()

    columns = [
        "id",
        "titulo",
        "descricao",
        "tipo_imovel",
        "preco",
        "endereco",
        "latitude",
        "longitude",
    ]

    return [
        dict(zip(columns, row))
        for row in rows
    ]