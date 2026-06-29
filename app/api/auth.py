from fastapi import APIRouter, Depends

from app.database.session import get_db
from app.schemas.user import UserCreate, UserResponse, UserLogin
from app.services import auth_service
from app.api.deps import get_current_user
from app.models.user import User

router = APIRouter()


@router.post("/register", response_model=UserResponse)
async def register(user_in: UserCreate, db=Depends(get_db)):
    return await auth_service.register_user(db, user_in)
@router.post("/login")
async def login(user_in: UserLogin, db=Depends(get_db)):
    print("[api/auth] /login called with", user_in.email)
    resp = await auth_service.login_user(db, user_in)
    print("[api/auth] /login returning")
    return resp

@router.post("/logout")
def logout():
    return {"message": "Successfully logged out"}
@router.get("/me", response_model=UserResponse)
async def get_me(current_user: User = Depends(get_current_user)):
    return current_user

