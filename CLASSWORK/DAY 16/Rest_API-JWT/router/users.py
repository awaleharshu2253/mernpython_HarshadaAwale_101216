from fastapi import APIRouter
from fastapi import Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from utils import success, error
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv

import os
import jwt

load_dotenv()
router = APIRouter()

class User(BaseModel):
    name: str    
    email: str    
    role: str

class SignIn(BaseModel):
    email: str    
    password: str

class NewUser(User):
    password: str

#SignIn 
@router.post("/signin")
def signin(body: SignIn, request: Request):
    db = request.state.db
    with db.cursor(dictionary=True) as cursor:
        sql = "SELECT * FROM users WHERE email = %s"
        cursor.execute(sql, (body.email,))
        user = cursor.fetchone()
    if not user or user["passwd"] != body.password:
        return JSONResponse(
            status_code=401,
            content=error("Invalid email or password")
        )
    payload = {
        "id": user["id"],
        "role": user["role"],
        "exp": datetime.now(timezone.utc) + timedelta(hours=1)
    }

    token = jwt.encode(
        payload,
        os.environ["JWT_SECRET"],
        algorithm="HS256"
    )

    return success(
        {
            "token": token,
            "id": user["id"],
            "name": user["name"],
            "email": user["email"],
            "role": user["role"]
        }
    )

#Get Users
@router.get("/")
def get_users(request: Request):
    db = request.state.db

    with db.cursor() as cursor:
        sql = "select id, name, email, role from users"
        cursor.execute(sql)
        users = cursor.fetchall()

        if users:
            return success(users)
        else:
            return error("User not found")

#Get user by id
@router.get("/{id}")
def get_user(id: int, request: Request):
    db = request.state.db

    with db.cursor() as cursor:
        sql = "select id, name, email, role from users where id = %s"
        cursor.execute(sql,(id,))
        user = cursor.fetchone()

        if user:
            return success(user)
        else:
            return error("User not found")

# Insert user
@router.post("/")
def add_user(user: NewUser, request: Request):
    db = request.state.db

    with db.cursor() as cursor:
        sql = "Insert into users (name,email,passwd,role) values (%s,%s,%s,%s)"
        values = (user.name, user.email, user.password,user.role)
        cursor.execute(sql,values)
        db.commit()

        if cursor.rowcount == 1:
            return ("User created successfully.")
        else:
            return error("User not created")

# Update user
@router.put("/{id}")
def update_user(id: int, request: Request, user: User):
    db = request.state.db

    with db.cursor() as cursor:
        sql = "Update users SET name = %s, email = %s, role = %s where id = %s"
        values = (user.name, user.email, user.role, id)
        cursor.execute(sql,values)
        db.commit()

        if cursor.rowcount == 1:
            return ("User updated successfully.")
        else:
            return error("User not updated")

# Delete User
@router.delete("/{id}")
def delete_user(id: int, user: User, request: Request):
    db = request.state.db

    with db.cursor() as cursor:
        sql = "Delete from users where id = %s"

        cursor.execute(sql, (id,))

        db.commit()

        if cursor.rowcount == 1:
            return ("User deleted successfully.")
        else:
            return error("User not deleted")
