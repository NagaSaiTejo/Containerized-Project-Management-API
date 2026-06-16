from sqlalchemy.orm import Session
from src.database.repository import ProjectRepository
from src.api.schemas import ProjectCreate, ProjectUpdate
from src.core.exceptions import NotFoundException, ForbiddenException

class ProjectService:
    def __init__(self, db: Session):
        self.project_repo = ProjectRepository(db)

    def create_project(self, project_in: ProjectCreate, owner_id: int):
        return self.project_repo.create_project(
            name=project_in.name,
            description=project_in.description,
            owner_id=owner_id
        )

    def get_projects(self, owner_id: int, skip: int = 0, limit: int = 100):
        return self.project_repo.get_projects_by_owner_id(owner_id=owner_id, skip=skip, limit=limit)

    def get_project(self, project_id: int, owner_id: int):
        project = self.project_repo.get_project_by_id(project_id)
        if not project:
            raise NotFoundException(detail="Project not found")
        if project.owner_id != owner_id:
            raise ForbiddenException(detail="Not enough permissions")
        return project

    def update_project(self, project_id: int, project_in: ProjectUpdate, owner_id: int):
        project = self.get_project(project_id, owner_id)
        return self.project_repo.update_project(
            project=project,
            name=project_in.name,
            description=project_in.description
        )

    def delete_project(self, project_id: int, owner_id: int):
        project = self.get_project(project_id, owner_id)
        self.project_repo.delete_project(project)
