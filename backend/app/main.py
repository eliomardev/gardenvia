import os

import psycopg
from fastapi import FastAPI

app = FastAPI(
    title="GardenVIA API",
    version="0.1.0",
)


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "gardenvia-api",
    }


@app.get("/health/database")
def health_database():
    database_url = os.getenv("DATABASE_URL")

    try:
        with psycopg.connect(database_url) as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT version();")
                postgres_version = cursor.fetchone()[0]

                cursor.execute("SELECT PostGIS_Version();")
                postgis_version = cursor.fetchone()[0]

        return {
            "status": "ok",
            "database": "connected",
            "postgresql": postgres_version,
            "postgis": postgis_version,
        }

    except Exception as error:
        return {
            "status": "error",
            "database": "disconnected",
            "detail": str(error),
        }
