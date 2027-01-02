from fastapi import FastAPI

from app.routers import tasks, users

app = FastAPI(
    title="Task Management API",
    description="REST API for management tasks and users",
    version="1.0.0",
)

app.include_router(router=users.router, prefix="/auth", tags=["Authentication"])
app.include_router(router=tasks.router, prefix="/tasks", tags=["Tasks"])
