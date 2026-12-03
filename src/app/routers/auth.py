from fastapi import APIRouter, Depends
from src.app.db.schemas.user import UserInCreate, UserInLogin, UserWithToken, UserOutput
from sqlalchemy.orm import Session
from src.app.service.userService import UserService
from src.app.core.database import get_db

authRouter = APIRouter(tags=["auth"])

@authRouter.post("/login", response_model=UserWithToken)
def login(loginDetails: UserInLogin, session: Session = Depends(get_db)):
    try: 
        return UserService(session=session).login(login_details=loginDetails)
    except Exception as error:
        print(error)
        raise error

@authRouter.post("/signup", status_code=201, response_model=UserOutput)
def signup(signupDetails: UserInCreate, session: Session = Depends(get_db)):
    try:
        return UserService(session=session).sign_up(user_details=signupDetails)
    except Exception as error:
        print(error)
        raise error
   