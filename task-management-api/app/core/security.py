from datetime import UTC, datetime, timedelta
from typing import Any

import jwt
from pwdlib import PasswordHash

from app.core.config import settings

password_hash = PasswordHash.recommended()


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


def verify_access_token(token: str) -> dict:
    try:
        payload = jwt.decode(
            token,
            key=settings.secret_key,
            algorithms=[settings.algorithm],
        )

        return payload

    except jwt.InvalidTokenError:
        raise ValueError("Invalid or expired access token") from None
