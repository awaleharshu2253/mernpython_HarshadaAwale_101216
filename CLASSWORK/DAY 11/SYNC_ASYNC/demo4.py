
from fastapi import FastAPI
import time

app = FastAPI()

# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to Sunbeam API"
    }

# Courses API
@app.get("/courses")
def get_courses():
    print("Course request started")

    time.sleep(3)

    print("Course request completed")

    return {
        "courses": ["Python", "ReactJS", "MySQL"]
    }
