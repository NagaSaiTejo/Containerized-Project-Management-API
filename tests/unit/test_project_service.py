import pytest
from src.services.project_service import ProjectService
from src.api.schemas import ProjectCreate, ProjectUpdate
from src.core.exceptions import ForbiddenException, NotFoundException

def test_create_project(db, test_user):
    project_service = ProjectService(db)
    project_in = ProjectCreate(name="Unit Test Project", description="Test Desc")
    project = project_service.create_project(project_in, owner_id=test_user.id)
    assert project.name == "Unit Test Project"
    assert project.owner_id == test_user.id

def test_get_project(db, test_user):
    project_service = ProjectService(db)
    project_in = ProjectCreate(name="Get Project", description="Desc")
    project = project_service.create_project(project_in, owner_id=test_user.id)
    
    fetched = project_service.get_project(project.id, owner_id=test_user.id)
    assert fetched.id == project.id

def test_get_project_forbidden(db, test_user):
    project_service = ProjectService(db)
    project_in = ProjectCreate(name="Forbidden Project", description="Desc")
    project = project_service.create_project(project_in, owner_id=test_user.id)
    
    with pytest.raises(ForbiddenException):
        project_service.get_project(project.id, owner_id=999)

def test_update_project(db, test_user):
    project_service = ProjectService(db)
    project_in = ProjectCreate(name="Update Me", description="Desc")
    project = project_service.create_project(project_in, owner_id=test_user.id)
    
    update_in = ProjectUpdate(name="Updated")
    updated = project_service.update_project(project.id, update_in, owner_id=test_user.id)
    assert updated.name == "Updated"
    assert updated.description == "Desc"
