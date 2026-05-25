from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.core.config import settings

@asynccontextmanager
async def lifespan(app:FastAPI):
    print(f"Starting up {settings.PROJECT_NAME}...")
    yield
    print("Shutting down cleanly...")

app=FastAPI(
    title=settings.PROJECT_NAME,
    lifespan=lifespan
)

@app.get("/")
async def health_check():
    return {"status":"ok","debug":settings.DEBUG_MODE}