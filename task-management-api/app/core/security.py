from datetime import UTC, datetime, timedelta
from typing import Annotated, Any

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pwdlib import PasswordHash
from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.database import get_db
from app.models.user import User

password_hash = PasswordHash.recommended()

security = HTTPBearer()


def hash_password(password: str) -> str:
    return password_hash.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return password_hash.verify(plain_password, hashed_password)


def create_access_token(data: dict[str, Any]) -> str:
    data_copy = data.copy()
    exp = datetime.now(UTC) + timedelta(minutes=settings.access_token_expire_minutes)

    data_copy["exp"] = exp

    token = jwt.encode(
        payload=data_copy,
        algorithm=settings.algorithm,
        key=settings.secret_key,
    )

    return token


def verify_access_token(token: str) -> dict[str, Any]:
    try:
        payload = jwt.decode(
            token,
            key=settings.secret_key,
            algorithms=[settings.algorithm],
        )

        return payload
    except jwt.InvalidTokenError:
        raise ValueError("Invalid or expired access token") from None


def _credentials_exception() -> HTTPException:
    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
    )


def get_current_user(
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(security)],
    db: Annotated[Session, Depends(get_db)],
) -> User:
    try:
        payload = verify_access_token(token=credentials.credentials)
    except ValueError:
        raise _credentials_exception()

    try:
        id_user = int(payload["sub"])
    except KeyError, ValueError, TypeError:
        raise _credentials_exception()

    user = db.get(User, id_user)

    if user is None:
        raise _credentials_exception()

    if not user.is_active:
        raise _credentials_exception()

    return user


def get_current_admin(user: Annotated[User, Depends(get_current_user)]) -> User:
    if user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Not enough permissions"
        )

    return user
