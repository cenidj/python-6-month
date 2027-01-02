from fastapi import HTTPException, status
from sqlalchemy import Sequence, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, selectinload

from app.models.task import Task
from app.models.user import User
from app.schemas.task import TaskCreate


def create_task(db: Session, task_data: TaskCreate, current_user: User) -> Task:
    task = Task(
        title=task_data.title,
        description=task_data.description,
        is_completed=task_data.completed,
        user_id=current_user.id,
    )

    try:
        db.add(task)
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A database constraint prevented the task from being saved",
        ) from exc

    db.refresh(task)
    return task


def get_tasks(db: Session) -> Sequence[Task]:
    stmt = select(Task).options(selectinload(Task.user))
    tasks = db.scalars(stmt).all()

    return tasks
