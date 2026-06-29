from fastapi import APIRouter, Depends, HTTPException
from typing import List, Optional

from app.database.session import get_db
from app.schemas.user import UserResponse, UserCreate
from app.api.deps import get_current_user
from app.models.user import User
from app.repositories import user_repo
from app.services import auth_service

router = APIRouter()


@router.post("/", response_model=UserResponse)
async def register_user(user_in: UserCreate, db=Depends(get_db)):
    """Register a new user."""
    return await auth_service.register_user(db, user_in)


@router.get("/", response_model=List[UserResponse])
async def get_users(search: Optional[str] = None, skip: int = 0, limit: int = 100, db=Depends(get_db), current_user: User = Depends(get_current_user)):
    """Get users with optional search by name or email."""
    return await user_repo.search_users(db, search=search or "", skip=skip, limit=limit)


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: str, db=Depends(get_db), current_user: User = Depends(get_current_user)):
    """Get user by ID."""
    user = await user_repo.get_user_by_id(db, user_id=user_id)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
