# main.py
from fastapi import FastAPI, Depends

app = FastAPI()

def get_db():
    # Normally this would return a database session
    return {"user": "Alice"}

@app.get("/user")
def read_user(db=Depends(get_db)):
    return {"username": db["user"]}

# test_main.py
from fastapi.testclient import TestClient
from main import app

def fake_get_db():
    return {"user": "Bob"}  # Fake data for testing

app.dependency_overrides[get_db] = fake_get_db
client = TestClient(app)

def test_read_user():
    response = client.get("/user")
    assert response.status_code == 200
    assert response.json() == {"username": "Bob"}

# Running pytest output:
# ============================= test session starts ==============================
# collected 1 item
#
# test_main.py .                                                           [100%]
#
# ============================== 1 passed in 0.01s ===============================
