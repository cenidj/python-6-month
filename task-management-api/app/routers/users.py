from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserResponse
from app.services.user_service import create_user

router = APIRouter()

db_dependency = Annotated[Session, Depends(get_db)]


@router.post(
    "/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED
)
def new_user(db: db_dependency, user_data: UserCreate) -> User:
    user = create_user(db=db, user_data=user_data)
    return user
