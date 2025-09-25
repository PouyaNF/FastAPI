# main.py
from fastapi import FastAPI

app = FastAPI()

@app.get("/hello")
def read_hello():
    return {"message": "Hello, World!"}

# test_main.py
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_hello():
    response = client.get("/hello")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, World!"}

# Running in terminal:
# pytest
#
# Output:
# ============================= test session starts ==============================
# collected 1 item
#
# test_main.py .                                                           [100%]
#
# ============================== 1 passed in 0.01s ===============================






###### second example

# main.py
from fastapi import FastAPI

app = FastAPI()

@app.post("/items/")
def create_item(item: dict):
    return {"item": item}

# test_main.py
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_item():
    response = client.post("/items/", json={"name": "Book", "price": 10})
    assert response.status_code == 200
    assert response.json() == {"item": {"name": "Book", "price": 10}}

def test_invalid_item():
    response = client.post("/items/", json=None)
    assert response.status_code == 422  # Unprocessable Entity


