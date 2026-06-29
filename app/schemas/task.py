from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
from app.schemas.user import UserResponse

class TaskBase(BaseModel):
    title: str
    description: str
    status: Optional[str] = "TODO"
    priority: Optional[str] = "MEDIUM"
    projectId: str = Field(alias="project_id")
    assigneeId: Optional[str] = Field(default=None, alias="assignee_id")
    dueDate: Optional[datetime] = Field(default=None, alias="due_date")

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None
    assigneeId: Optional[str] = Field(default=None, alias="assignee_id")
    dueDate: Optional[datetime] = Field(default=None, alias="due_date")

class TaskResponse(TaskBase):
    id: str
    createdAt: datetime = Field(alias="created_at")
    updatedAt: datetime = Field(alias="updated_at")
    assignee: Optional[UserResponse] = None

    class Config:
        populate_by_name = True
        from_attributes = True
