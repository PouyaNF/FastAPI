from fastapi import FastAPI
app = FastAPI()

@app.put("/hello")
def update_hello():
    return {"message": "Hello updated with PUT"}

@app.delete("/hello")
def delete_hello():
    return {"message": "Hello deleted with DELETE"}
