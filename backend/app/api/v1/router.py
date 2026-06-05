"""API v1 router - aggregates all endpoint routers."""

from fastapi import APIRouter

from app.api.v1.auth import router as auth_router
from app.api.v1.projects import router as projects_router
from app.api.v1.chapters import router as chapters_router
from app.api.v1.convert import router as convert_router
from app.api.v1.scripts import router as scripts_router

api_router = APIRouter()

api_router.include_router(auth_router, prefix="/auth", tags=["认证"])
api_router.include_router(projects_router, prefix="/projects", tags=["项目"])
api_router.include_router(chapters_router, prefix="/projects/{project_id}/chapters", tags=["章节"])
api_router.include_router(convert_router, prefix="/projects/{project_id}/convert", tags=["转换"])
api_router.include_router(scripts_router, prefix="/scripts", tags=["剧本"])
