from collections.abc import Sequence
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.security import create_access_token, get_current_admin, get_current_user
from app.db.database import get_db
from app.models.user import User
from app.schemas.user import TokenResponse, UserCreate, UserLogin, UserResponse
from app.services.user_service import authenticate_user, create_user, get_users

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


@router.post("/login", status_code=status.HTTP_200_OK, response_model=TokenResponse)
def login(db: db_dependency, login_credentials: UserLogin) -> TokenResponse:
    user = authenticate_user(
        db=db, email=login_credentials.email, password=login_credentials.password
    )

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials"
        )

    token = create_access_token({"sub": str(user.id)})

    return TokenResponse(access_token=token, token_type="bearer")


@router.get("/me", response_model=UserResponse)
def current_user(
    user: Annotated[User, Depends(get_current_user)],
) -> UserResponse:

    return UserResponse.model_validate(user)


@router.get("/admin", response_model=UserResponse)
def current_admin(user: Annotated[User, Depends(get_current_admin)]) -> UserResponse:
    return UserResponse.model_validate(user)
