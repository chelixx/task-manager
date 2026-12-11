from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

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

    @app.post("/api/tasks", status_code=201)
    def create_task(payload: TaskCreate):
        nonlocal next_id
        title = payload.title.strip()
        if not title:
            raise HTTPException(status_code=422, detail="Название задачи не может быть пустым")

        task = {"id": next_id, "title": title, "completed": False}
        next_id += 1
        tasks.append(task)
        return task

    @app.get("/")
    def index():
        return FileResponse(BASE_DIR / "static" / "index.html")

    app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
    return app


app = create_app()


