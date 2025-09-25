from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    username: str
    email: str
    password: str

class UserOut(BaseModel):
    username: str
    email: str

@app.post("/users", response_model=UserOut)
def create_user(user: User):
    return user

# Example input:
# {
#   "username": "john",
#   "email": "john@example.com",
#   "password": "secret123"
# }
#
# Example output:
# {
#   "username": "john",
#   "email": "john@example.com"
# }
