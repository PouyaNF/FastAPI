from fastapi import FastAPI
from typing import Optional
app = FastAPI()

@app.get("/items")
def read_items(q: Optional[str] = None):
    if q:
        return {"query": q}
    return {"message": "No query provided"}
