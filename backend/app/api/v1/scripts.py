"""Script management endpoints."""

from fastapi import APIRouter

router = APIRouter()


@router.get("/{job_id}/versions")
async def list_versions(job_id: str):
    """List all script versions for a job."""
    return {"message": f"TODO: list versions for job {job_id}"}


@router.get("/{job_id}/versions/{version}")
async def get_version(job_id: str, version: int):
    """Get a specific version's YAML content."""
    return {"message": f"TODO: get version {version} of job {job_id}"}


@router.put("/{job_id}/versions/{version}")
async def update_version(job_id: str, version: int):
    """Save manually edited version."""
    return {"message": f"TODO: update version {version} of job {job_id}"}


@router.post("/{job_id}/versions/{version}/export")
async def export_script(job_id: str, version: int):
    """Export script as yaml/json/pdf."""
    return {"message": f"TODO: export version {version} of job {job_id}"}


@router.post("/{job_id}/versions/{version}/validate")
async def validate_script(job_id: str, version: int):
    """Validate YAML schema."""
    return {"message": f"TODO: validate version {version} of job {job_id}"}
