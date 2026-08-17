from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.dependencies.authorization import require_admin
from app.models.models import User
from app.schemas.schemas import ResourceCreate, ResourceResponse, UserResponse
from app.services.resource_service import create_resource, delete_resource, get_resource

router = APIRouter(prefix="/admin", tags=["Admin"])


@router.get("/users", response_model=list[UserResponse])
def get_all_users(
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    return db.query(User).all()


@router.post("/resources", response_model=ResourceResponse, status_code=201)
def admin_create_resource(
    data: ResourceCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    return create_resource(
        db=db,
        title=data.title,
        description=data.description,
        content=data.content,
        owner_id=admin.id,
    )


@router.delete("/resources/{resource_id}", status_code=204)
def admin_delete_resource(
    resource_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    resource = get_resource(db, resource_id)

    if not resource:
        raise HTTPException(
            status_code=404,
            detail="Resource không tồn tại",
        )

    delete_resource(db, resource)
    return None


@router.patch("/users/{user_id}/status")
def change_user_status(
    user_id: int,
    status_value: str,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    if status_value not in {"active", "locked", "inactive"}:
        raise HTTPException(
            status_code=400,
            detail="Status không hợp lệ",
        )

    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User không tồn tại",
        )

    user.status = status_value
    db.commit()
    db.refresh(user)

    return {
        "message": "Cập nhật trạng thái thành công",
        "user_id": user.id,
        "status": user.status,
    }
