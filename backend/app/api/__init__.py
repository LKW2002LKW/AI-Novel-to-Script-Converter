"""API dependencies."""

from typing import Annotated

from fastapi import Depends, Header

from app.core.security import verify_token
from app.core.exceptions import AppException
from app.db.session import async_session_factory


async def get_db():
    """Get a database session."""
    async with async_session_factory() as session:
        yield session


async def get_current_user(authorization: Annotated[str | None, Header()] = None) -> dict:
    """Extract and verify the current user from JWT token."""
    if authorization is None or not authorization.startswith("Bearer "):
        raise AppException(
            status_code=401,
            code="UNAUTHORIZED",
            message="Missing or invalid authorization header",
        )

    token = authorization.removeprefix("Bearer ")
    payload = verify_token(token)
    if payload is None:
        raise AppException(
            status_code=401,
            code="UNAUTHORIZED",
            message="Invalid or expired token",
        )

    return {"user_id": payload.get("sub"), "token_type": payload.get("type")}


CurrentUser = Annotated[dict, Depends(get_current_user)]
DBSession = Annotated[..., Depends(get_db)]
