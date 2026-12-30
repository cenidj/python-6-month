from collections.abc import Sequence
from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserResponse
from app.services.user_service import create_user, get_users

router = APIRouter()

db_dependency = Annotated[Session, Depends(get_db)]


@router.get("/users", response_model=list[UserResponse])
def users(db: db_dependency) -> Sequence[User]:
    return get_users(db)


@router.post(
    "/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED
)
def new_user(db: db_dependency, user_data: UserCreate) -> User:
    user = create_user(db=db, user_data=user_data)
    return user
