from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from src.api.schemas import TaskCreate, TaskResponse, TaskUpdate
from src.database.database import get_db
from src.api.deps import get_current_user
from src.services.task_service import TaskService
from src.database.models import User

router = APIRouter(tags=["tasks"])

@router.post("/projects/{projectId}/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(projectId: int, task_in: TaskCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task_service = TaskService(db)
    return task_service.create_task(project_id=projectId, task_in=task_in, owner_id=current_user.id)

@router.get("/projects/{projectId}/tasks", response_model=List[TaskResponse])
def get_tasks(projectId: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task_service = TaskService(db)
    return task_service.get_tasks(project_id=projectId, owner_id=current_user.id)

@router.get("/tasks/{id}", response_model=TaskResponse)
def get_task(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task_service = TaskService(db)
    return task_service.get_task(id, owner_id=current_user.id)

@router.put("/tasks/{id}", response_model=TaskResponse)
def update_task(id: int, task_in: TaskUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task_service = TaskService(db)
    return task_service.update_task(id, task_in, owner_id=current_user.id)

@router.delete("/tasks/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task_service = TaskService(db)
    task_service.delete_task(id, owner_id=current_user.id)
