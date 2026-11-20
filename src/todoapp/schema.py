from pydantic import BaseModel, Field, ConfigDict


class TodoRequest(BaseModel):
    title: str = Field(min_length=3, max_length=50)
    description: str | None = Field(default=None, min_length=3, max_length=150)
    priority: int = Field(gt=0, lt=6)
    complete: bool = False


class TodoResponse(TodoRequest):
    id: int
    model_config = ConfigDict(from_attributes=True)
