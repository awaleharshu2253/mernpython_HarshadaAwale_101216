import time

def get_message():
    time.sleep(5)
    return "Hello world"

print("Application started")

message = get_message()

print(message)

print("Application Completed")