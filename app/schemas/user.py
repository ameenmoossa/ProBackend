from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional

class UserBase(BaseModel):
    name: str
    email: EmailStr
    role: Optional[str] = "DEVELOPER"
    avatarUrl: Optional[str] = Field(default="", alias="avatar_url")

class UserCreate(UserBase):
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(UserBase):
    id: str
    createdAt: datetime = Field(alias="created_at")

    class Config:
        populate_by_name = True
        from_attributes = True
