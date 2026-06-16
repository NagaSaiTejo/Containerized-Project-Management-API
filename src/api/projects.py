from typing import List
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session
from src.api.schemas import ProjectCreate, ProjectResponse, ProjectUpdate
from src.database.database import get_db
from src.api.deps import get_current_user
from src.services.project_service import ProjectService
from src.database.models import User

router = APIRouter(prefix="/projects", tags=["projects"])

@router.post("", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED)
def create_project(project_in: ProjectCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    project_service = ProjectService(db)
    return project_service.create_project(project_in, owner_id=current_user.id)

@router.get("", response_model=List[ProjectResponse])
def get_projects(skip: int = Query(0, ge=0), limit: int = Query(100, ge=1), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    project_service = ProjectService(db)
    return project_service.get_projects(owner_id=current_user.id, skip=skip, limit=limit)

@router.get("/{id}", response_model=ProjectResponse)
def get_project(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    project_service = ProjectService(db)
    return project_service.get_project(id, owner_id=current_user.id)

@router.put("/{id}", response_model=ProjectResponse)
def update_project(id: int, project_in: ProjectUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    project_service = ProjectService(db)
    return project_service.update_project(id, project_in, owner_id=current_user.id)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_project(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    project_service = ProjectService(db)
    project_service.delete_project(id, owner_id=current_user.id)
