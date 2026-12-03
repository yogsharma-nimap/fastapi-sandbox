from fastapi import FastAPI, Depends
from contextlib import asynccontextmanager
from src.app.util.init_db import create_tables
from src.app.util.protectRoute import get_current_user
from src.app.routers.auth import authRouter
from src.app.db.schemas.user import UserOutput

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables() # Initialize the database before the app starts
    yield

app = FastAPI(lifespan=lifespan)

app.include_router(router=authRouter, prefix="/auth")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/protected")
def read_protected(user: UserOutput = Depends(get_current_user)):
    return {"data": user}