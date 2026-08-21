import psycopg

from app.core.config import settings


def get_connection():
    return psycopg.connect(settings.database_url)


def check_database() -> dict:
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("SELECT version();")
            postgres_version = cursor.fetchone()[0]

            cursor.execute("SELECT PostGIS_Version();")
            postgis_version = cursor.fetchone()[0]

    return {
        "postgresql": postgres_version,
        "postgis": postgis_version,
    }