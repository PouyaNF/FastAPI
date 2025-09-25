from fastapi import FastAPI, Depends, HTTPException

app = FastAPI()

# Fake database session
def get_db():
    db = {"users": {"alice": "password123"}}
    try:
        yield db
    finally:
        print("DB session closed")

# Dependency: get current user
def get_current_user(db=Depends(get_db)):
    username = "alice"  # normally taken from request token
    if username not in db["users"]:
        raise HTTPException(status_code=401, detail="User not found")
    return {"username": username}

@app.get("/profile")
def read_profile(current_user=Depends(get_current_user)):
    return {"message": f"Hello {current_user['username']}"}

# Example request: GET /profile
# Example response:
# {"message": "Hello alice"}
