from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name:str
    age:int
    password:str

class UserResponce(BaseModel):
    name:str
    age:int

@app.get("/user", response_model=UserResponce)
def get_user():
    return{
        "name":"Supriya",
        "age":23,
        "password":"123456"
    }