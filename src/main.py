from fastapi import FastAPI
from contextlib import asynccontextmanager
from src.app.util.init_db import create_tables
from src.app.routers.auth import authRouter

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables() # Initialize the database before the app starts
    yield

app = FastAPI(lifespan=lifespan)

app.include_router(router=authRouter, prefix="/auth")

@app.get("/health")
def health():
    return {"status": "ok"}