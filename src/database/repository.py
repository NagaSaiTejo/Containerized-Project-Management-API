from typing import List, Optional
from sqlalchemy.orm import Session
from src.database.models import User, Project, Task

class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_user(self, email: str, hashed_password: str) -> User:
        db_user = User(email=email, hashed_password=hashed_password)
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user

    def get_user_by_email(self, email: str) -> Optional[User]:
        return self.db.query(User).filter(User.email == email).first()

    def get_user_by_id(self, user_id: int) -> Optional[User]:
        return self.db.query(User).filter(User.id == user_id).first()


class ProjectRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_project(self, name: str, description: Optional[str], owner_id: int) -> Project:
        db_project = Project(name=name, description=description, owner_id=owner_id)
        self.db.add(db_project)
        self.db.commit()
        self.db.refresh(db_project)
        return db_project

    def get_project_by_id(self, project_id: int) -> Optional[Project]:
        return self.db.query(Project).filter(Project.id == project_id).first()

    def get_projects_by_owner_id(self, owner_id: int, skip: int = 0, limit: int = 100) -> List[Project]:
        return self.db.query(Project).filter(Project.owner_id == owner_id).offset(skip).limit(limit).all()

    def update_project(self, project: Project, name: Optional[str] = None, description: Optional[str] = None) -> Project:
        if name is not None:
            project.name = name
        if description is not None:
            project.description = description
        self.db.commit()
        self.db.refresh(project)
        return project

    def delete_project(self, project: Project) -> None:
        self.db.delete(project)
        self.db.commit()


class TaskRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_task(self, title: str, description: Optional[str], status: str, project_id: int, due_date=None) -> Task:
        db_task = Task(title=title, description=description, status=status, project_id=project_id, due_date=due_date)
        self.db.add(db_task)
        self.db.commit()
        self.db.refresh(db_task)
        return db_task

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        return self.db.query(Task).filter(Task.id == task_id).first()

    def get_tasks_by_project_id(self, project_id: int) -> List[Task]:
        return self.db.query(Task).filter(Task.project_id == project_id).all()

    def update_task(self, task: Task, title: Optional[str] = None, description: Optional[str] = None, status: Optional[str] = None, due_date=None) -> Task:
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        if status is not None:
            task.status = status
        if due_date is not None:
            task.due_date = due_date
        self.db.commit()
        self.db.refresh(task)
        return task

    def delete_task(self, task: Task) -> None:
        self.db.delete(task)
        self.db.commit()
