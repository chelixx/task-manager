from pydantic import BaseModel, Field


class TaskCreate(BaseModel):
    """Модель для создания новой задачи."""

    title: str = Field(
        min_length=1,
        max_length=120,
        description="Название задачи"
    )

