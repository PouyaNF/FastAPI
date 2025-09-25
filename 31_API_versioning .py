from fastapi import FastAPI, APIRouter
from pydantic import BaseModel

app = FastAPI()

# Version 1 router
router_v1 = APIRouter(prefix="/api/v1/users", tags=["users v1"])

class UserV1(BaseModel):
    name: str

@router_v1.get("/", summary="Get users (v1)", description="Returns a simple list of users in version 1.")
def get_users_v1():
    return [{"name": "Alice"}]

# Version 2 router
router_v2 = APIRouter(prefix="/api/v2/users", tags=["users v2"])

class UserV2(BaseModel):
    id: int
    name: str
    email: str

@router_v2.get("/", summary="Get users (v2)", description="Returns an extended list of users with IDs and emails.")
def get_users_v2():
    return [{"id": 1, "name": "Alice", "email": "alice@example.com"}]

app.include_router(router_v1)
app.include_router(router_v2)
