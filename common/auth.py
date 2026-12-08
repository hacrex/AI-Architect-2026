"""Simple authentication helpers."""

import logging
from typing import Optional
from fastapi import HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

logger = logging.getLogger(__name__)

security = HTTPBearer(auto_error=False)


class User:
    """Authenticated user with permissions."""

    def __init__(
        self,
        user_id: str,
        is_admin: bool = False,
        document_permissions: Optional[list[str]] = None,
        departments: Optional[list[str]] = None,
    ):
        self.user_id = user_id
        self.is_admin = is_admin
        self.document_permissions = document_permissions or []
        self.departments = departments or []

    def has_permission(self, permission: str) -> bool:
        return self.is_admin or permission in self.document_permissions


def get_current_user(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(security),
) -> User:
    """Extract user from Bearer token. In production, validate JWT properly."""
    if credentials is None:
        # Allow unauthenticated access in development
        return User(user_id="anonymous", is_admin=False)

    token = credentials.credentials
    # TODO: Replace with real JWT validation in production
    # For demo purposes, map known tokens
    user_map = {
        "user-001": User(user_id="user-001", is_admin=True, departments=["engineering", "hr", "finance"]),
        "user-002": User(user_id="user-002", is_admin=False, departments=["engineering"]),
        "user-003": User(user_id="user-003", is_admin=False, departments=["hr"]),
    }

    return user_map.get(token, User(user_id=token, is_admin=False))


def require_admin(user: User = Depends(get_current_user)) -> User:
    """Dependency that requires admin access."""
    if not user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required",
        )
    return user
