from __future__ import annotations

from typing import Optional
from datetime import datetime
from pydantic import BaseModel

from app.schemas.user import UserResponse

class Task(BaseModel):
    id: Optional[str] = None
    title: str
    description: str
    status: Optional[str] = "TODO"
    priority: Optional[str] = "MEDIUM"

    project_id: Optional[str] = None
    assignee_id: Optional[str] = None
    due_date: Optional[datetime] = None

    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    # Optional expanded object (if repository populates it)
    assignee: Optional[UserResponse] = None

