from sqlalchemy.orm import Session

from app.models.models import LearningResource


def get_all_resources(db: Session):
    return db.query(LearningResource).all()


def get_resource(db: Session, resource_id: int):
    return (
        db.query(LearningResource)
        .filter(LearningResource.id == resource_id)
        .first()
    )


def create_resource(
    db: Session,
    title: str,
    description: str | None,
    content: str,
    owner_id: int,
):
    resource = LearningResource(
        title=title,
        description=description,
        content=content,
        owner_id=owner_id,
    )

    db.add(resource)
    db.commit()
    db.refresh(resource)

    return resource


def update_resource(
    db: Session,
    resource: LearningResource,
    title: str | None,
    description: str | None,
    content: str | None,
):
    if title is not None:
        resource.title = title
    if description is not None:
        resource.description = description
    if content is not None:
        resource.content = content

    db.commit()
    db.refresh(resource)

    return resource


def delete_resource(db: Session, resource: LearningResource):
    db.delete(resource)
    db.commit()
