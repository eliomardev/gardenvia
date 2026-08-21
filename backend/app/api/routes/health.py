from fastapi import APIRouter

from app.core.database import check_database


router = APIRouter(
    prefix="/health",
    tags=["Health"],
)


@router.get("")
def health():
    return {
        "status": "ok",
        "service": "gardenvia-api",
    }


@router.get("/database")
def health_database():
    try:
        database = check_database()

        return {
            "status": "ok",
            "database": "connected",
            **database,
        }

    except Exception as error:
        return {
            "status": "error",
            "database": "disconnected",
            "detail": str(error),
        }