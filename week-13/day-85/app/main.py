import random
from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException, status

app = FastAPI(title="Authentication and authorization")


class User:
    def __init__(self, id, name, rol):
        self.id = id
        self.name = name
        self.rol = rol


# Example of current users
users = [
    User(id=1, name="Cesario", rol="admin"),
    User(id=2, name="Carlos", rol="user"),
    User(id=3, name="Maria", rol="user"),
]


def get_current_user(header_user_id: Annotated[int, Header(alias="X-User-ID")]):
    current_user = next((user for user in users if user.id == header_user_id), None)
    if current_user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found"
        )

    return current_user


def require_admin(current_user: Annotated[User, Depends(get_current_user)]):

    if current_user.rol != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Admin privileges needed"
        )

    return current_user


@app.get("/profile")
def profiles(authenticated: Annotated[User, Depends(get_current_user)]):
    return authenticated


@app.get("/admin")
def admin(current_user: Annotated[User, Depends(require_admin)]):
    return current_user


@app.delete("/users/{user_id}", dependencies=[Depends(require_admin)])
def delete_user(user_id: int):
    return {"Delete": user_id}
