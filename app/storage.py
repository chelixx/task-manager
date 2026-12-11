from typing import TypedDict


class Task(TypedDict):
    id: int
    title: str
    completed: bool


class InMemoryTaskStorage:
    """Простое хранилище задач в оперативной памяти."""

    def __init__(self):
        self._tasks: list[Task] = []
        self._next_id = 1

    def get_all(self) -> list[Task]:
        """Возвращает все задачи."""
        return [task.copy() for task in self._tasks]

    def create(self, title: str) -> Task:
        """Создает новую задачу."""

        task: Task = {
            "id": self._next_id,
            "title": title,
            "completed": False
        }

        self._tasks.append(task)
        self._next_id += 1

        return task.copy()
