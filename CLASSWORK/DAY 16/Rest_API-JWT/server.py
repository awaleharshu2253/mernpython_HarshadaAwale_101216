from fastapi import FastAPI
from fastapi import Request
from database import get_connection
from dotenv import load_dotenv
from router import books
from router import users
from auth import authenticate, authorize_admin

import os
import uvicorn

load_dotenv()
app = FastAPI()

# Database Middleware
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

# Authentication and Authorization Middleware
@app.middleware("http")
async def auth_middleware(request: Request, call_next):
    path = request.url.path.rstrip("/")
    method = request.method

    # Public API - Sign In
    if path == "/users/signin" and method == "POST":
        return await call_next(request)

    # Protected APIs

    if (
        path == "/users"
        or path == "/books"
    ):

        # Authentication

        response = authenticate(request)

        if response is not None:
            return response

        # Authorization - User APIs

        if path == "/users":
            response = authorize_admin(request)

            if response is not None:
                return response

    return await call_next(request)    

# Register Routers
app.include_router(books.router, prefix="/books")
app.include_router(users.router, prefix="/users")

# Start Server
if __name__ == "__main__":
    uvicorn.run("server:app",port=int(os.getenv("PORT", 5000)),reload=True)