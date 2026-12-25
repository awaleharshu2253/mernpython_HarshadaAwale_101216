from fastapi import FastAPI

app = FastAPI();

courses=[
    {"id":1 , "name":"HARI"},
     {"id":2 , "name":"RADHEY"},
      {"id":3 , "name":"SHYMA"},  
]
@app.get("/")
def home():
    return {"message":"HAre KRishna"}
@app.get("/courses")
def get_courses():
    return courses