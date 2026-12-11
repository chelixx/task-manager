from fastapi import Request
from app.storage import InMemoryTaskStorage


def get_task_storage(request: Request) -> InMemoryTaskStorage:
    """Возвращает хранилище задач текущего приложения."""

    return request.app.state.task_storage
