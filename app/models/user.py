from __future__ import annotations

from typing import Optional
from pydantic import BaseModel, Field

# Note: This codebase was partially migrated; routers/schemas expect a
# `User` type with attribute-style access.

class User(BaseModel):
    id: Optional[str] = None
    name: str
    email: str
    hashed_password: str
    role: Optional[str] = "DEVELOPER"
    avatar_url: str = Field(default="")
    created_at: Optional[str] = None

    class Config:
        populate_by_name = True

