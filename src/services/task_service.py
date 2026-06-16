from sqlalchemy.orm import Session
from src.database.repository import TaskRepository
from src.services.project_service import ProjectService
from src.api.schemas import TaskCreate, TaskUpdate
from src.core.exceptions import NotFoundException

class TaskService:
    def __init__(self, db: Session):
        self.task_repo = TaskRepository(db)
        self.project_service = ProjectService(db)

    def create_task(self, project_id: int, task_in: TaskCreate, owner_id: int):
        # Validate project exists and belongs to user
        self.project_service.get_project(project_id, owner_id)
        
        return self.task_repo.create_task(
            title=task_in.title,
            description=task_in.description,
            status=task_in.status,
            project_id=project_id,
            due_date=task_in.due_date
        )

    def get_tasks(self, project_id: int, owner_id: int):
        self.project_service.get_project(project_id, owner_id)
        return self.task_repo.get_tasks_by_project_id(project_id)

    def get_task(self, task_id: int, owner_id: int):
        task = self.task_repo.get_task_by_id(task_id)
        if not task:
            raise NotFoundException(detail="Task not found")
        # Validate project ownership
        self.project_service.get_project(task.project_id, owner_id)
        return task

    def update_task(self, task_id: int, task_in: TaskUpdate, owner_id: int):
        task = self.get_task(task_id, owner_id)
        return self.task_repo.update_task(
            task=task,
            title=task_in.title,
            description=task_in.description,
            status=task_in.status,
            due_date=task_in.due_date
        )

    def delete_task(self, task_id: int, owner_id: int):
        task = self.get_task(task_id, owner_id)
        self.task_repo.delete_task(task)
