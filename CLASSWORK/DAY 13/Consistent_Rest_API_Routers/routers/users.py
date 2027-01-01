from fastapi import APIRouter
from fastapi import Request
from pydantic import BaseModel
from utils import success, error

router = APIRouter()

class User(BaseModel):
    name: str
    email: str 
    role: str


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
def add_user(user: User, request: Request):
    db = request.state.db

    with db.cursor() as cursor:
        sql = "Insert into users (name,email,role) values (%s,%s,%s)"
        values = (user.name, user.email, user.role)
        cursor.execute(sql,values)
        db.commit()

        if cursor.rowcount == 1:
            return ("User created successfully.")
        else:
            return error("User not created")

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