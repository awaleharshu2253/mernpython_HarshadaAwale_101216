from fastapi import FastAPI
from pydantic import BaseModel
from db import get_connection

app = FastAPI();

class User(BaseModel):
    name: str
    email: str
    role: str

@app.get("/users")
def get_users():
    db = get_connection()
    cursor = db.cursor(dictionary=True)
    sql = "select id, name, email, role from users"
    cursor.execute(sql)

    user = cursor.fetchall()

    return user

#Get By ID
@app.get("/users/{id}")
def get_users(id: int):
    db = get_connection();
    try:
        cursor = db.cursor(dictionary=True)

        sql = "select id, name, email, role from users where id = %s"

        cursor.execute(sql,(id,))

        user = cursor.fetchone()

        return user

    finally:
        db.close()

# Add New User
@app.post("/users")
def add_users(user: User):
    db = get_connection()

    try:
        cursor = db.cursor(dictionary=True)

        sql = "Insert into users (name,email,role) values (%s,%s,%s)"
        values = (user.name, user.email, user.role)
        cursor.execute(sql, values)
        db.commit()

        return{
             "message": "User added successfully"
        }

    finally:
        db.close()

# Update User

@app.put("/users/{id}")
def update_user(id: int, user: User):
    db = get_connection()

    try:
        cursor = db.cursor(dictionary=True)

        sql = "Update users SET name = %s, email = %s, role = %s where id = %s"

        values = (user.name, user.email, user.role, id)

        cursor.execute(sql,values)

        db.commit()

        return{
                     "message": "User updated successfully"
                }


    finally:
        db.close()

# Delete user
@app.delete("/users/{id}")
def delete_user(id: int):
    db = get_connection()

    try:
        cursor = db.cursor(dictionary=True)

        sql = "Delete from users where id = %s"

        cursor.execute(sql,(id,))

        db.commit()

        return{
            "message": "User deleted successfully"
        }
    
    finally:
        db.close()

    role:str

@app.get("/users")
def get_users():
    db = get_connection();
    cursor = db.cursor()
    sql = "select id , name,email,role from users"
    cursor.excute(sql)
    user = cursor.fetchall()
    
    return user

#GETBYID
@app.get("/users/{id}")
def get_users(id: int):
    db = get_connection();
    try:
        cursor = db.cursor(dictionary=True)

        sql = "select id, name, email, role from users where id = %s"

        cursor.execute(sql,(id,))

        user = cursor.fetchone()

        return user

    finally:
        db.close()

# Add New User
@app.post("/users")
def add_users(user: User):
    db = get_connection()

    try:
        cursor = db.cursor(dictionary=True)

        sql = "Insert into users (name,email,role) values (%s,%s,%s)"
        values = (user.name, user.email, user.role)
        cursor.execute(sql, values)
        db.commit()

        return{
             "message": "User added successfully"
        }

    finally:
        db.close()

#Update
@app.put("/users/{id}")
def update_users(id:int,user : User):
    db = get_connection()

    try:
        cursor = db.cursor(dictionary=True)
         
        sql = "Update users SET name = %s, email = %s, role = %s where id = %s"
         
        values = (user.name, user.email, user.role, id)
         
        cursor.execute(sql,values)
         
        db.commit()
         
        return{
              "message": "User updated successfully"
                }
         

    finally:
        db.close()  

# Delete user
@app.delete("/users/{id}")
def delete_user(id: int):
    db = get_connection()

    try:
        cursor = db.cursor(dictionary=True)

        sql = "Delete from users where id = %s"

        cursor.execute(sql,(id,))

        db.commit()

        return{
            "message": "User deleted successfully"
        }
    
    finally:
        db.close()
 