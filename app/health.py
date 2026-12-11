from fastapi import APIRouter

router = APIRouter(
    prefix="/api",
    tags=["service"]
)


@router.get("/health")
def health_check():
    """Проверка состояния приложения."""

    return {
        "status": "ok",
        "application": "Taskboard"
    }
