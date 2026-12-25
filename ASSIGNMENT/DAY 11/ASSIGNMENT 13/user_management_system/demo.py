from fastapi import FastAPI
from pydantic import BaseModel
from database import get_connection

app = FastAPI()

class User(BaseModel):
    name: str
    email: str
    role: str


def fetch_users(query, params=None):
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    try:
        cursor.execute(query, params or ())
        users = cursor.fetchall()
        return users

    finally:
        cursor.close()
        db.close()


@app.get("/")
def home():
    return {"message": "Welcome to User Management System API"}


@app.get("/users")
def get_users():
    return fetch_users("SELECT id, name, email, role FROM users")


@app.get("/admins")
def get_admins():
    query = "SELECT * FROM users WHERE role = %s"
    return fetch_users(query, ("ADMIN",))


@app.get("/staff")
def get_staff():
    query = "SELECT * FROM users WHERE role = %s"
    return fetch_users(query, ("STAFF",))


@app.get("/students")
def get_students():
    query = "SELECT * FROM users WHERE role = %s"
    return fetch_users(query, ("STUDENT",))
