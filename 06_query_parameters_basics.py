from fastapi import FastAPI

app = FastAPI()

@app.get("/items")
def read_items(q: str):
    return {"query": q}
