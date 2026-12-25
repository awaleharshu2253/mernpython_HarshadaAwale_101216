
from fastapi import FastAPI
from pydantic import BaseModel
from database import get_connection

app = FastAPI()


class User(BaseModel):
    name: str
    email: str
    role: str


@app.get("/")
def home():
    return {"message": "Welcome to User Management System API"}


@app.get("/users")
def get_users():
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    try:
        cursor.execute("SELECT id, name, email, role FROM users")
        users = cursor.fetchall()
        return users

    finally:
        cursor.close()
        db.close()
