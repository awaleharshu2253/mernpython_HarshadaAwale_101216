import asyncio

async def get_courses():

    print("Fetching courses...")

    await asyncio.sleep(3)

    return ["Python", "ReactJS", "MySQL"]

async def main():

    print("Application started")

    courses = await get_courses()

    print(courses)

    print("Application completed")
    
asyncio.run(main())