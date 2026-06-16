import pytest
from src.services.task_service import TaskService
from src.services.project_service import ProjectService
from src.api.schemas import TaskCreate, ProjectCreate
from src.database.models import TaskStatusEnum

def test_create_task(db, test_user):
    project_service = ProjectService(db)
    project = project_service.create_project(ProjectCreate(name="Task Proj"), test_user.id)
    
    task_service = TaskService(db)
    task_in = TaskCreate(title="New Task", status=TaskStatusEnum.TODO)
    task = task_service.create_task(project.id, task_in, test_user.id)
    
    assert task.title == "New Task"
    assert task.project_id == project.id

def test_get_tasks_for_project(db, test_user):
    project_service = ProjectService(db)
    project = project_service.create_project(ProjectCreate(name="Multi Task Proj"), test_user.id)
    
    task_service = TaskService(db)
    task_service.create_task(project.id, TaskCreate(title="Task 1"), test_user.id)
    task_service.create_task(project.id, TaskCreate(title="Task 2"), test_user.id)
    
    tasks = task_service.get_tasks(project.id, test_user.id)
    assert len(tasks) >= 2
