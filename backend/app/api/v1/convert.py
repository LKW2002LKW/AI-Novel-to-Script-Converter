"""AI conversion endpoints."""

from fastapi import APIRouter

router = APIRouter()


@router.post("")
async def start_conversion(project_id: str):
    """Start AI conversion task."""
    return {"message": f"TODO: start conversion for project {project_id}"}


@router.get("/jobs")
async def list_jobs(project_id: str):
    """List conversion jobs for a project."""
    return {"message": f"TODO: list jobs for project {project_id}"}


@router.get("/jobs/{job_id}")
async def get_job(project_id: str, job_id: str):
    """Get job details and progress."""
    return {"message": f"TODO: get job {job_id}"}


@router.get("/jobs/{job_id}/stream")
async def stream_progress(project_id: str, job_id: str):
    """SSE stream for real-time conversion progress."""
    return {"message": f"TODO: SSE stream for job {job_id}"}


@router.delete("/jobs/{job_id}")
async def cancel_job(project_id: str, job_id: str):
    """Cancel or delete a conversion job."""
    return {"message": f"TODO: cancel job {job_id}"}
