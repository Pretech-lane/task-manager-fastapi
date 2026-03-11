from fastapi import FastAPI
from app.database import database
from app.models.user import User
from app.models.task import Task
from app.routers import auth, tasks

app = FastAPI(
    title="Task Manager API",
    description="Production-structured task management system",
    version="1.0.0"
)

@app.on_event("startup")
def startup():
    """Runs ONCE when server starts."""
    database.connect(reuse_if_open=True)
    database.create_tables([User, Task], safe=True)
    print("✅ DB connected | Tables ready")

@app.on_event("shutdown")
def shutdown():
    """Runs ONCE when server stops."""
    if not database.is_closed():
        database.close()

# Register routers — order matters for /docs display
app.include_router(auth.router)
app.include_router(tasks.router)

@app.get("/health")
def health_check():
    return {"status": "ok", "message": "Task Manager API running"}


# run.py (project root)
import uvicorn
if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)