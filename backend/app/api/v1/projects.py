"""Project management endpoints."""

from fastapi import APIRouter

router = APIRouter()


@router.get("")
async def list_projects():
    """List user's projects."""
    return {"message": "TODO: list projects"}


@router.post("")
async def create_project():
    """Create a new project."""
    return {"message": "TODO: create project"}


@router.get("/{project_id}")
async def get_project(project_id: str):
    """Get project details."""
    return {"message": f"TODO: get project {project_id}"}


@router.patch("/{project_id}")
async def update_project(project_id: str):
    """Update project info."""
    return {"message": f"TODO: update project {project_id}"}


@router.delete("/{project_id}")
async def delete_project(project_id: str):
    """Delete project (soft delete)."""
    return {"message": f"TODO: delete project {project_id}"}
