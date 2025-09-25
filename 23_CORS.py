from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allowed frontend origins
origins = [
    "http://localhost:3000",
    "https://frontend.example.com",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,       # only these origins can call API
    allow_credentials=True,      # allow cookies or auth headers
    allow_methods=["*"],         # allow all HTTP methods
    allow_headers=["*"],         # allow all request headers
)

@app.get("/items")
async def read_items():
    return {"items": ["apple", "banana"]}

# Example request (from http://localhost:3000):
# fetch("http://localhost:8000/items", { credentials: "include" })
#
# Example response headers:
# Access-Control-Allow-Origin: http://localhost:3000
# Access-Control-Allow-Credentials: true
#
# Example response body:
# {"items": ["apple", "banana"]}
