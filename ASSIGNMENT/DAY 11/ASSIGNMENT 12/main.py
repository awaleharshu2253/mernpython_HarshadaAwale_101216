from fastapi import FastAPI
import time
import asyncio

app = FastAPI()


# Q4
@app.get("/courses/sync")
def get_courses_sync():

    print("Sync request started")

    time.sleep(3)

    print("Sync request completed")

    return {
        "courses": ["Python", "ReactJS", "MySQL"]
    }


# Q5
@app.get("/courses/async")
async def get_courses_async():

    print("Async request started")

    await asyncio.sleep(3)

    print("Async request completed")

    return {
        "courses": ["Python", "ReactJS", "MySQL"]
    }
