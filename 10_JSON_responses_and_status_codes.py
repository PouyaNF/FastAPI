from fastapi import FastAPI, status

app = FastAPI()

@app.get("/success")
def success():
    return {"message": "Request OK"}

@app.post("/created", status_code=status.HTTP_201_CREATED)
def created():
    return {"message": "Item created"}


