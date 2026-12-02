from fastapi import APIRouter
from src.app.db.schemas.user import UserInCreate, UserInLogin

authRouter = APIRouter(tags=["auth"])

@authRouter.post("/login")
def login(loginDetails: UserInLogin):
    return {"message": loginDetails}

@authRouter.post("/signup")
def signup(signupDetails: UserInCreate):
    return {"message": signupDetails}