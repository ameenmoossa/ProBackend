from __future__ import annotations

from typing import Optional
from pydantic import BaseModel

class Project(BaseModel):
    id: Optional[str] = None
    name: str
    description: str
    status: Optional[str] = "ACTIVE"
    created_at: Optional[str] = None
    updated_at: Optional[str] = None

