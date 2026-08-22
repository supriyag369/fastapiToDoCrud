from fastapi import FastAPI, Depends,Header,HTTPException

app = FastAPI()

# def common_logic():
#     return {
#         "message":"Common Login executed"
#     }

# @app.get("/home")
# def home(data = Depends(common_logic)):
#     return data

#REUSABLE Logic using get_current user in 2 apis (profile and dashboard)
# def get_current_user():
#     return {
#         "user":"Supriya"
#     }

# @app.get('/profile')
# def profile(user = Depends(get_current_user)):
#     return user

# @app.get('/dashboard')
# def dashboard(user = Depends(get_current_user)):
#     return user

# for auth   import Headr and Http Exception
#create one method/function for token
def verify_token(token:str = Header(None)):
    if token != "mysecrettoken":
        raise HTTPException(
            status_code=401,
            detail="Unauthorized"
        )
    return {"user":"Authorized User"}

@app.get("/secure-data")
def secure_data(user= Depends(verify_token)):
    return{
        "message":"Secure data accessed",
        "user":user
    }
    