import asyncio

async def display_message():
    print("Display message...")

    await asyncio.sleep(3)

    print("Message Displayed...")

async def main():
    print("Before display message...")

    task = display_message()

    print("After display message")

    await task

asyncio.run(main())