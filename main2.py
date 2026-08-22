from fastapi import FastAPI, status, HTTPException,Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI()

# # by using http status code
# @app.post('/create_user', status_code=status.HTTP_201_CREATED)
# def create_user():
#     return{
#         "message":"User created"
#     }

# # Userfriendly message
# @app.get("/user")
# def get_users():
#     return{
#         "status":"true",
#         "data":{
#             "name":"Supriya",
#             "age":23
#         }
#     }

class UserNotFoundException(Exception):
    def __init__(self, name):
        self.name = name

# GLOBAL EXCEPTION HANDLER
@app.exception_handler(UserNotFoundException)
def user_not_found_handler(request:Request, exc:UserNotFoundException):
    return JSONResponse(
        status_code=404,
        content={
            "status":"error",
            "message": f"User {exc.name} not found"
        }
    )

@app.get("/users/{name}")
def get_user(name:str):
    if name != "supriya":
        raise UserNotFoundException(name)
    return{
        'id':1,
        'name':'supriya'
    }

# @app.get("/users/{user_id}")
# def get_user(user_id:int):
#     if user_id != 1:
#         raise UserNotFoundException(
#             status_code=404,
#             detail="User Not Found"
#         )
#     return{
#         'id':1,
#         'name':'supriya'
#     }
        