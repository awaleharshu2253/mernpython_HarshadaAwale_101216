from fastapi import FastAPI
from fastapi import Request
from database import get_connection
from dotenv import load_dotenv
from routers import users

import os
import uvicorn

load_dotenv()

app = FastAPI()


@app.middleware("http")
async def database_middleware(request: Request, call_next):
    db = get_connection()
    print("Database connected")
    request.state.db = db
    try:
        response = await call_next(request)
        return response
    finally:
        db.close()
        print("Database connection returned to pool")
        

app.include_router(users.router, prefix="/users")

if __name__ == "__main__":
    uvicorn.run("main:app", 
    port=int(os.getenv("PORT", 5000)), 
    reload=True)