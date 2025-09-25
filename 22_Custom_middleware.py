import time
from fastapi import FastAPI, Request

app = FastAPI()

@app.middleware("http")
async def log_request_time(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    duration = time.time() - start_time
    print(f"Request to {request.url.path} took {duration:.4f} seconds")
    return response

@app.get("/")
async def home():
    return {"message": "Hello Middleware"}

# Example request: GET /
# Console output: Request to / took 0.0012 seconds
# Example response: {"message": "Hello Middleware"}
