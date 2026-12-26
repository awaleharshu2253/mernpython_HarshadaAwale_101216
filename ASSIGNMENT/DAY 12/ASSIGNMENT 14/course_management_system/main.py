from fastapi import FastAPI
from database import get_connection

app = FastAPI()


# Common function to retrieve courses
def get_courses(query):

    db = get_connection()
    cursor = db.cursor(dictionary=True)

    try:
        cursor.execute(query)
        courses = cursor.fetchall()

        return courses

    finally:
        cursor.close()
        db.close()


# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to Sunbeam Course Management System API"
    }


# Get All Courses
@app.get("/courses")
def get_all_courses():
    query = "SELECT * FROM courses"
    return get_courses(query)


# Get Active Courses
@app.get("/active-courses")
def get_active_courses():
    query = "SELECT * FROM courses WHERE status = 'ACTIVE'"
    return get_courses(query)


# Get Inactive Courses
@app.get("/inactive-courses")
def get_inactive_courses():
    query = "SELECT * FROM courses WHERE status = 'INACTIVE'"
    return get_courses(query)


# Get Internship Courses
@app.get("/internship-courses")
def get_internship_courses():
    query = "SELECT * FROM courses WHERE category = 'INTERNSHIP'"
    return get_courses(query)


# Get Affordable Courses
@app.get("/affordable-courses")
def get_affordable_courses():
    query = "SELECT * FROM courses WHERE fees < 10000"
    return get_courses(query)


# Get Course Names and Duration
@app.get("/course-names")
def get_course_names():
    query = "SELECT course_name, duration FROM courses"
    return get_courses(query)


# Get Sorted Courses
@app.get("/sorted-courses")
def get_sorted_courses():
    query = "SELECT * FROM courses ORDER BY fees ASC"
    return get_courses(query)