from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Fake database

users = {}

# Data model
class User(BaseModel):
    name: str
    age: intuvicorn main:app --reload

# Home route
@app.get("/")
def home():
    return {"message": "API is running"}

# CREATE user
@app.post("/users/{user_id}")
def create_user(user_id: int, user: User):
    users[user_id] = user
    return {"message": "User created", "data": user}

# READ user
@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id in users:
        return users[user_id]
    return {"error": "User not found"}

# UPDATE user
@app.put("/users/{user_id}")
def update_user(user_id: int, user: User):
    if user_id in users:
        users[user_id] = user
        return {"message": "User updated"}
    return {"error": "User not found"}

# DELETE user
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    if user_id in users:
        del users[user_id]
        return {"message": "User deleted"}
    return {"error": "User not found"}