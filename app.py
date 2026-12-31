"""Demo backend for Old App Check."""
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Login(BaseModel):
    email: str
    password: str


@app.post("/login")
def login(body: Login):
    return {"token": "demo-token", "user_id": 1}


@app.get("/profile")
def profile():
    return {"user_id": 1, "name": "Asha", "email": "asha@example.com"}
