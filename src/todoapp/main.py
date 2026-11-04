from fastapi import FastAPI, HTTPException, Path, status

from todoapp.depends import db_dep
from todoapp.schema import TodoResponse, TodoRequest
from todoapp.models import Todo

app = FastAPI()


# models.Base.metadata.create_all(bind=engine)


@app.get("/", status_code=status.HTTP_200_OK)
def read_all(db: db_dep) -> list[TodoResponse]:
    return [TodoResponse.model_validate(todo) for todo in db.query(Todo).all()]


@app.get("/todo/{todo_id}", status_code=status.HTTP_200_OK)
def read_todo_by_id(db: db_dep, todo_id: int = Path(gt=0)) -> TodoResponse:
    todo_model = db.query(Todo).filter(Todo.id == todo_id).one_or_none()
    if todo_model is None:
        raise HTTPException(status_code=404, detail="Todo not found.")

    return TodoResponse.model_validate(todo_model)


@app.post("/todo", status_code=status.HTTP_201_CREATED)
def create_todo(db: db_dep, request: TodoRequest) -> None:
    todo_model = Todo(**request.model_dump())
    db.add(todo_model)
    db.commit()


@app.put("/todo/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def update_todo(db: db_dep, todo_request: TodoRequest, todo_id: int = Path(gt=0)) -> None:
    todo_model = db.query(Todo).filter(Todo.id == todo_id).one_or_none()
    if todo_model is None:
        raise HTTPException(status_code=404, detail="Todo not found.")

    todo_model.title = todo_request.title
    todo_model.description = todo_request.description
    todo_model.priority = todo_request.priority
    todo_model.complete = todo_request.complete

    db.add(todo_model)
    db.commit()


@app.delete("/todo/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(db: db_dep, todo_id: int = Path(gt=0)) -> None:
    todo_model = db.query(Todo).filter(Todo.id == todo_id).one_or_none()
    if todo_model is None:
        raise HTTPException(status_code=404, detail="Todo not found.")

    db.query(Todo).filter(Todo.id == todo_id).delete()
    db.commit()
