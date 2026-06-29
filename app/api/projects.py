from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.database.session import get_db
from app.schemas.project import ProjectCreate, ProjectUpdate, ProjectResponse
from app.api.deps import get_current_user
from app.models.user import User
from app.repositories import project_repo

router = APIRouter()

@router.get("/", response_model=List[ProjectResponse])
async def get_projects(skip: int = 0, limit: int = 100, db=Depends(get_db), current_user: User = Depends(get_current_user)):
    return await project_repo.get_projects(db, skip=skip, limit=limit)

@router.post("/", response_model=ProjectResponse)
async def create_project(project_in: ProjectCreate, db=Depends(get_db), current_user: User = Depends(get_current_user)):
    return await project_repo.create_project(db, project_in)

@router.get("/{project_id}", response_model=ProjectResponse)
async def get_project(project_id: str, db=Depends(get_db), current_user: User = Depends(get_current_user)):
    project = await project_repo.get_project(db, project_id=project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project

@router.put("/{project_id}", response_model=ProjectResponse)
async def update_project(project_id: str, project_in: ProjectUpdate, db=Depends(get_db), current_user: User = Depends(get_current_user)):
    project = await project_repo.update_project(db, project_id=project_id, project_update=project_in)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project

@router.delete("/{project_id}", response_model=ProjectResponse)
async def delete_project(project_id: str, db=Depends(get_db), current_user: User = Depends(get_current_user)):
    project = await project_repo.delete_project(db, project_id=project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project