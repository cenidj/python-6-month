from fastapi import FastAPI

app = FastAPI(
    title="Task Management API",
    description="REST API for management tasks and users",
    version="1.0.0",
)


@app.get("/")
def root():
    return {"message": "Task Management API is running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
