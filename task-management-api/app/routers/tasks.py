from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.db.database import get_db
from app.models.user import User
from app.schemas.task import TaskCreate, TaskResponse
from app.services.task_service import create_task, get_tasks

router = APIRouter()

db_dependency = Annotated[Session, Depends(get_db)]


@router.get("/", response_model=list[TaskResponse])
def read_tasks(db: db_dependency) -> list[TaskResponse]:
    tasks = get_tasks(db=db)

    return tasks


@router.post("/", response_model=TaskResponse)
def new_task(
    db: db_dependency,
    current_user: Annotated[User, Depends(get_current_user)],
    task_data: TaskCreate,
) -> TaskResponse:
    task = create_task(db=db, task_data=task_data, current_user=current_user)

    return task
