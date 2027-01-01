from fastapi import Request
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
from utils import error

import jwt
import os

load_dotenv()

# Authentication
def authenticate(request: Request):
    authorization = request.headers.get("Authorization")

    if not authorization:
        return JSONResponse(
            status_code=401,
            content=error("Token not found")
        )

    parts = authorization.split()

    if len(parts) != 2 or parts[0].lower() != "bearer":
        return JSONResponse(
            status_code=401,
            content=error("Invalid token")
        )

    token = parts[1]

    try:
        user = jwt.decode(    
            token,
            os.environ["JWT_SECRET"],
            algorithms=["HS256"],
            options={"require": ["exp", "id", "role"]}
        )
        request.state.user = user

        return None

    except jwt.ExpiredSignatureError:
        return JSONResponse(
            status_code=401,
            content=error("Token expired")
        )

    except jwt.InvalidTokenError:
        return JSONResponse(
            status_code=401,
            content=error("Invalid token")
        )

def authorize_admin(request: Request):
    if request.state.user["role"] != "ROLE_ADMIN":
        return JSONResponse(
            status_code=403,
            content=error("Access denied")
        )
    return None
