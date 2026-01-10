from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def greet():
    return {"message": "Hello, World!"}


@app.get("/working")
def how():
    return {"message ":"from working"}