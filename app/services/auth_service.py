from sqlalchemy.orm import Session

from app.core.security import hash_password, verify_password
from app.models.models import User


def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()


def register_user(
    db: Session,
    email: str,
    password: str,
    full_name: str,
):
    if get_user_by_email(db, email):
        return None

    user = User(
        email=email,
        password_hash=hash_password(password),
        full_name=full_name,
        role="user",
        status="active",
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def authenticate_user(
    db: Session,
    email: str,
    password: str,
):
    user = get_user_by_email(db, email)

    if not user:
        return None

    if not verify_password(password, user.password_hash):
        return None

    return user
