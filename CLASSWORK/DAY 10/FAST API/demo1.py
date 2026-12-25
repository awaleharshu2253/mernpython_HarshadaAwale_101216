# Import
from fastapi import FastAPI

# Create App
app = FastAPI()

# Call API
@app.get("/")
def get_message():
    return{"message":"Welcome To The Sunbeam"}