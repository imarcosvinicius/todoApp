from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import FastAPI, HTTPException, Path, status
from sqlalchemy import select

from todoapp.database import engine, Base
from todoapp.depends import db_dep
from todoapp.models import Todo
from todoapp.schema import TodoResponse, TodoRequest


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(lifespan=lifespan)


TodoIdPath = Annotated[int, Path(gt=0)]

@app.get("/todos", status_code=status.HTTP_200_OK)
def read_all(db: db_dep) -> list[TodoResponse]:
    todos = db.scalars(select(Todo)).all()
    return [TodoResponse.model_validate(todo) for todo in todos]


@app.get("/todos/{todo_id}", status_code=status.HTTP_200_OK)
def read_todo_by_id(db: db_dep, todo_id: TodoIdPath) -> TodoResponse:
    todo_model = db.scalar(select(Todo).where(Todo.id == todo_id))
    if todo_model is None:
        raise HTTPException(status_code=404, detail="Todo not found.")

    return TodoResponse.model_validate(todo_model)


@app.post("/todos", status_code=status.HTTP_201_CREATED)
def create_todo(db: db_dep, request: TodoRequest) -> TodoResponse:
    todo_model = Todo(**request.model_dump())
    db.add(todo_model)
    db.commit()
    db.refresh(todo_model)
    return TodoResponse.model_validate(todo_model)


@app.put("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def update_todo(db: db_dep, todo_request: TodoRequest, todo_id: TodoIdPath) -> None:
    todo_model = db.scalar(select(Todo).where(Todo.id == todo_id))
    if todo_model is None:
        raise HTTPException(status_code=404, detail="Todo not found.")

    todo_model.title = todo_request.title
    todo_model.description = todo_request.description
    todo_model.priority = todo_request.priority
    todo_model.complete = todo_request.complete

    db.commit()


@app.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(db: db_dep, todo_id: TodoIdPath) -> None:
    todo_model = db.scalar(select(Todo).where(Todo.id == todo_id))
    if todo_model is None:
        raise HTTPException(status_code=404, detail="Todo not found.")

    db.delete(todo_model)
    db.commit()
