from pydantic import BaseModel, Field
from app.constants import MIN_TITLE_LENGTH, MAX_TITLE_LENGTH


class TaskCreate(BaseModel):
    title: str = Field(
        min_length=MIN_TITLE_LENGTH,
        max_length=MAX_TITLE_LENGTH
    )


class TaskResponse(BaseModel):
    id: int
    title: str
    completed: bool
