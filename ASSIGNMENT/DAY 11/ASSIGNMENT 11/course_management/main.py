from fastapi import FastAPI
app = FastAPI()

#Q2
@app.get("/")
def home():
    return {
        "message " : "Welcome to Sunbeam Course Mangement System"
    }


#Q3
courses = [
    {"id": 1, "name": "Python", "duration": "1 Month"},
    {"id": 2, "name": "ReactJS", "duration": "1 Month"},
    {"id": 3, "name": "MySQL", "duration": "15 Days"},
    {"id": 4, "name": "FastAPI", "duration": "1 Month"},
    {"id": 5, "name": "MERN Stack", "duration": "3 Months"}
]

@app.get("/courses")
def get_courses():
    return courses

#Q4

faculty = [
     {"id": 1, "name": "Hari", "subject": "Python"},
        {"id": 2, "name": "Shyam", "subject": "ReactJS"},
        {"id": 3, "name": "Shyama", "subject": "MySQL"}
]
@app.get("/faculty")
def get_faculty():
    return faculty

schedules = [
    {"id": 1, "course": "Python", "time": "09:00 AM"},
    {"id": 2, "course": "ReactJS", "time": "11:00 AM"},
    {"id": 3, "course": "MySQL", "time": "02:00 PM"}
]


@app.get("/schedules")
def get_schedules():
    return schedules