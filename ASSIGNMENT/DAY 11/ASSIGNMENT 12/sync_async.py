import time
import asyncio

#Q1
def get_courses():
    print("....fetching courses....")
    time.sleep(3)
    return ["PYTHON", "REACTJS","MYSQL"]
print("Application started")

courses = get_courses()

print("Courses:", courses)

print("Application completed")

#Q2
async def get_faculty():
     print("....fetching faculty info....")
     await asyncio.sleep(3)
     return["Hari","Shyma","Vishakha"]

async def main():
    faculty = await get_faculty()

    print("Faculty:", faculty)


asyncio.run(main())