"""Authentication endpoints."""

from fastapi import APIRouter

router = APIRouter()


@router.post("/register")
async def register():
    """Register a new user."""
    return {"message": "TODO: register endpoint"}


@router.post("/login")
async def login():
    """Login with email and password."""
    return {"message": "TODO: login endpoint"}


@router.post("/refresh")
async def refresh_token():
    """Refresh access token."""
    return {"message": "TODO: refresh endpoint"}


@router.post("/logout")
async def logout():
    """Logout and invalidate refresh token."""
    return {"message": "TODO: logout endpoint"}


@router.get("/me")
async def get_me():
    """Get current user info."""
    return {"message": "TODO: me endpoint"}
