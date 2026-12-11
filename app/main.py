from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from app.config import APP_TITLE, APP_VERSION, STATIC_DIR
from app.schemas import TaskCreate, TaskResponse
from app.storage import InMemoryTaskStorage
from app.utils import normalize_title

from app.health import router as health_router

BASE_DIR = Path(__file__).resolve().parent.parent


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=120)


def create_app() -> FastAPI:
    app = FastAPI(title="Taskboard", version="0.1.0")
    app.include_router(health_router)
    tasks: list[dict] = []
    next_id = 1

    @app.get("/api/tasks")
    def list_tasks():
        return tasks

        @app.post(
        "/api/tasks",
        status_code=201,
        response_model=TaskResponse
    )
    def create_task(payload: TaskCreate):
        """Создание новой задачи."""

        try:
            title = normalize_title(payload.title)
        except ValueError as error:
            raise HTTPException(
                status_code=422,
                detail=str(error)
            ) from error

        return task_storage.create(title)

    @app.get("/")
    def index():
        return FileResponse(BASE_DIR / "static" / "index.html")

    app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
    return app


app = create_app()


