import asyncio
from fastapi import FastAPI

app = FastAPI()

# Async endpoint with non-blocking delay
@app.get("/async-task")
async def async_task():
    await asyncio.sleep(2)  # simulate waiting (non-blocking)
    return {"message": "Async task finished"}

# Regular blocking endpoint
@app.get("/blocking-task")
def blocking_task():
    import time
    time.sleep(2)  # simulate waiting (blocking)
    return {"message": "Blocking task finished"}

# Example requests:
# GET /async-task -> responds after 2 seconds
# GET /blocking-task -> responds after 2 seconds
#
# Difference: during async-task delay, server can handle other requests.
# During blocking-task delay, server is stuck and cannot serve others.
