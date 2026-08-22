from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

todos =[]

class ToDo(BaseModel):
    id:int
    todo:str
    completed:bool


@app.get("/")
def getData():
    return{"Server connected"}

@app.post("/todos")
def create_todo(todo:ToDo):
    todos.append(todo)
    return {
        "message":"Todo created",
        "data": todo
    }

@app.get("/todos")
def get_todos():
    return todos

@app.get("/todos/{todo_id}")
def get_todo(todo_id:int):
    for todo in todos:
        if todo.id == todo_id:
            return todo
    return {"todo not found"}

@app.put("/todos/{todo_id}")
def update_todo(todo_id:int, updatedTodo:ToDo):
    for index,todo in enumerate(todos):
        if todo.id == todo_id:
            todos[index] = updatedTodo
            return {
                "message":"Todo updated",
                "data": updatedTodo
            }
    return {"error":"Todo not found"}

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id:int):
    for index,todo in enumerate(todos):
        if todo.id == todo_id:
            todos.pop(index)
            return {"message":"Todo deleted"}
    return {"error":"Todo not found"}

