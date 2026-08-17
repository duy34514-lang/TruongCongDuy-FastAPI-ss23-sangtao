from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.dependencies.authentication import get_current_user
from app.models.models import User
from app.schemas.schemas import (
    ResourceCreate,
    ResourceResponse,
    ResourceUpdate,
)
from app.services.resource_service import (
    create_resource,
    delete_resource,
    get_all_resources,
    get_resource,
    update_resource,
)

router = APIRouter(prefix="/resources", tags=["Resources"])


@router.get("", response_model=list[ResourceResponse])
def list_resources(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_all_resources(db)


@router.get("/{resource_id}", response_model=ResourceResponse)
def read_resource(
    resource_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    resource = get_resource(db, resource_id)

    if not resource:
        raise HTTPException(
            status_code=404,
            detail="Resource không tồn tại",
        )

    return resource


@router.post("", response_model=ResourceResponse, status_code=201)
def create_my_resource(
    data: ResourceCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return create_resource(
        db=db,
        title=data.title,
        description=data.description,
        content=data.content,
        owner_id=current_user.id,
    )


@router.put("/{resource_id}", response_model=ResourceResponse)
def update_my_resource(
    resource_id: int,
    data: ResourceUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    resource = get_resource(db, resource_id)

    if not resource:
        raise HTTPException(
            status_code=404,
            detail="Resource không tồn tại",
        )

    if resource.owner_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="Bạn không có quyền sửa resource này",
        )

    return update_resource(
        db=db,
        resource=resource,
        title=data.title,
        description=data.description,
        content=data.content,
    )


@router.delete("/{resource_id}", status_code=204)
def delete_my_resource(
    resource_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    resource = get_resource(db, resource_id)

    if not resource:
        raise HTTPException(
            status_code=404,
            detail="Resource không tồn tại",
        )

    if resource.owner_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="Bạn không có quyền xóa resource này",
        )

    delete_resource(db, resource)
    return None
