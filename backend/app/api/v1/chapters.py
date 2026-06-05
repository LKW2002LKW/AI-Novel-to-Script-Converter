"""Chapter management endpoints."""

from fastapi import APIRouter

router = APIRouter()


@router.get("")
async def list_chapters(project_id: str):
    """List chapters of a project."""
    return {"message": f"TODO: list chapters for project {project_id}"}


@router.post("")
async def create_chapter(project_id: str):
    """Add a single chapter."""
    return {"message": f"TODO: create chapter in project {project_id}"}


@router.post("/batch")
async def batch_import_chapters(project_id: str):
    """Batch import chapters from file."""
    return {"message": f"TODO: batch import chapters to project {project_id}"}


@router.put("/{chapter_number}")
async def update_chapter(project_id: str, chapter_number: int):
    """Update chapter content."""
    return {"message": f"TODO: update chapter {chapter_number} in project {project_id}"}


@router.delete("/{chapter_number}")
async def delete_chapter(project_id: str, chapter_number: int):
    """Delete a chapter."""
    return {"message": f"TODO: delete chapter {chapter_number} from project {project_id}"}
