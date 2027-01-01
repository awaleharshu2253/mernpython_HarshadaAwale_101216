from fastapi import APIRouter
from fastapi import Request
from pydantic import BaseModel
from utils import success, error

router = APIRouter()

class Book(BaseModel):
    name: str    
    author: str    
    subject: str    
    price: float

# GET - All Books
@router.get("/")
def get_books(request: Request):
    db = request.state.db

    with db.cursor() as cursor:
        sql = "SELECT * FROM books"
        cursor.execute(sql)
        books = cursor.fetchall()
        if books:
            return success(books)
        else:
            return error("Books not found")