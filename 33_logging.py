from fastapi import FastAPI, Request
import logging
from prometheus_fastapi_instrumentator import Instrumentator

# --- Logging Setup ---
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

app = FastAPI()

# Middleware to log each request
@app.middleware("http")
async def log_requests(request: Request, call_next):
    logging.info(f"Incoming request: {request.method} {request.url}")
    response = await call_next(request)
    logging.info(f"Response status: {response.status_code}")
    return response

# --- Prometheus Integration ---
Instrumentator().instrument(app).expose(app)

@app.get("/")
async def read_root():
    return {"msg": "Hello with monitoring!"}
