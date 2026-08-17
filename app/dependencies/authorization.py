from fastapi import Depends, HTTPException

from app.dependencies.authentication import get_current_user
from app.models.models import User


def require_admin(
    current_user: User = Depends(get_current_user),
) -> User:
    if current_user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Chỉ Admin mới được sử dụng chức năng này",
        )

    return current_user
