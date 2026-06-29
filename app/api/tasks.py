from fastapi import APIRouter, Depends, HTTPException
from typing import List, Optional
from app.database.session import get_db
from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse
from app.api.deps import get_current_user
from app.models.user import User
from app.repositories import task_repo

router = APIRouter()

@router.get("/", response_model=List[TaskResponse])
async def get_tasks(project_id: Optional[str] = None, assignee_id: Optional[str] = None, skip: int = 0, limit: int = 100, db=Depends(get_db), current_user: User = Depends(get_current_user)):
    return await task_repo.get_tasks(db, project_id=project_id, assignee_id=assignee_id, skip=skip, limit=limit)

@router.post("/", response_model=TaskResponse)
async def create_task(task_in: TaskCreate, db=Depends(get_db), current_user: User = Depends(get_current_user)):
    return await task_repo.create_task(db, task_in)

@router.get("/{task_id}", response_model=TaskResponse)
async def get_task(task_id: str, db=Depends(get_db), current_user: User = Depends(get_current_user)):
    task = await task_repo.get_task(db, task_id=task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(task_id: str, task_in: TaskUpdate, db=Depends(get_db), current_user: User = Depends(get_current_user)):
    task = await task_repo.update_task(db, task_id=task_id, task_update=task_in)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.delete("/{task_id}", response_model=TaskResponse)
async def delete_task(task_id: str, db=Depends(get_db), current_user: User = Depends(get_current_user)):
    task = await task_repo.delete_task(db, task_id=task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task