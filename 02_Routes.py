from fastapi import FastAPI

app = FastAPI()

@app.get("/hello")
def say_hello():
    return {"message": "Hello from GET"}

@app.post("/hello")
def create_hello():
    return {"message": "Hello created with POST"}
