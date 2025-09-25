# config.py
from pydantic import BaseSettings

class Settings(BaseSettings):
    db_url: str
    api_key: str

    class Config:
        env_file = ".env"  # load variables from .env file

settings = Settings()

# main.py
from fastapi import FastAPI
from config import settings

app = FastAPI()

@app.get("/info")
def get_info():
    return {
        "db_url": settings.db_url,
        "api_key": settings.api_key
    }

# .env file (not checked into GitHub)
# DB_URL=postgresql://user:password@localhost:5432/mydb
# API_KEY=supersecret123

# Example response:
# {
#   "db_url": "postgresql://user:password@localhost:5432/mydb",
#   "api_key": "supersecret123"
# }
