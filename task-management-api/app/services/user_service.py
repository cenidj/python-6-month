from collections.abc import Sequence

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.security import hash_password, verify_password
from app.models.user import User
from app.schemas.user import UserCreate


def check_field_exists(field_to_check, db: Session, field_column, field_title):
    stmt = select(User).where(field_column == field_to_check)
    user_with_field_to_check = db.scalar(stmt)

    if user_with_field_to_check is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail=f"{field_title} already exists"
        )


def create_user(db: Session, user_data: UserCreate) -> User:

    check_field_exists(
        field_to_check=user_data.email,
        db=db,
        field_column=User.email,
        field_title="Email",
    )

    check_field_exists(
        field_to_check=user_data.username,
        db=db,
        field_column=User.username,
        field_title="Username",
    )

    hashed_password = hash_password(user_data.password)

    user = User(
        username=user_data.username,
        email=user_data.email,
        hashed_password=hashed_password,
    )

    try:
        db.add(user)
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A database constraint prevents the user from being saved",
        ) from exc

    db.refresh(user)
    return user


def get_users(db: Session) -> Sequence[User]:
    return db.scalars(select(User)).all()


def get_user_by_email(email: str, db: Session) -> User | None:
    stmt = select(User).where(User.email == email)
    user = db.scalar(stmt)

    return user


def authenticate_user(db: Session, email: str, password: str) -> User | None:
    user = get_user_by_email(email=email, db=db)

    if user is None:
        return

    if not verify_password(password, user.hashed_password):
        return

    if not user.is_active:
        return

    return user
