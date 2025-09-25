#main.py

from fastapi import FastAPI
from app.routers import users, items

app = FastAPI()

# Include routers from different modules
app.include_router(users.router)
app.include_router(items.router)

#app/routers/users.py
from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/")
def get_users():
    return [{"id": 1, "name": "Alice"}]

#app/routers/items.py
from fastapi import APIRouter

router = APIRouter(prefix="/items", tags=["items"])

@router.get("/")
def get_items():
    return [{"id": 1, "item": "Book"}]
