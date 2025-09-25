from fastapi import FastAPI
from sqlalchemy import create_engine, text
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

app = FastAPI()

# --- Synchronous Example ---
SYNC_DATABASE_URL = "sqlite:///./sync_example.db"
sync_engine = create_engine(SYNC_DATABASE_URL, echo=True)

@app.get("/sync-users")
def get_users_sync():
    with sync_engine.connect() as conn:
        result = conn.execute(text("SELECT 'alice' AS username"))
        return {"users": [dict(row._mapping) for row in result]}


# --- Asynchronous Example ---
ASYNC_DATABASE_URL = "sqlite+aiosqlite:///:memory:"
async_engine = create_async_engine(ASYNC_DATABASE_URL, echo=True)
AsyncSessionLocal = async_sessionmaker(bind=async_engine, expire_on_commit=False)

@app.get("/async-users")
async def get_users_async():
    async with AsyncSessionLocal() as session:
        result = await session.execute(text("SELECT 'bob' AS username"))
        rows = result.mappings().all()
        return {"users": [dict(r) for r in rows]}
