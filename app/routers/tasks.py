from fastapi import APIRouter, HTTPException, Depends, Query
from typing import Dict, List, Optional
from app.schemas.task import TaskCreate, TaskResponse, TaskUpdate
from app.models.tasks import Task
from app.models.user import User
from app.dependencies import get_current_user

router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.post("/", response_model=TaskResponse, status_code=201)
def create_task(task_data: TaskCreate, current_user: User = Depends(get_current_user)):
    task =Task.create(
        title=task_data.title,
        description=task_data.description,
        due_date=task_data.due_date,
        owner=current_user
    )
    return task

router.get("/", response_model=list[TaskResponse])
def get_tasks(current_user: User = Depends(get_current_user), 
              completed: Optional[bool] = Query(None),     # ?completed=true or ?completed=false
              skip: int = Query(0, ge=0),                  # Pagination offset
              limit: int = Query(10, ge=1, le=100)         # Pagination size
              ): 
    """Get all tasks for current user. Supports filtering + pagination."""
    query = Task.select().where(Task.owner == current_user)
    if completed is not None:
        query = query.where(Task.completed == completed)
    return list(query.offset(skip).limit(limit))

@router.put("/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    task_data: TaskUpdate,
    current_user: User = Depends(get_current_user)
):
    try:
        task = Task.get(Task.id == task_id, Task.owner == current_user)
    except Task.DoesNotExist:
        raise HTTPException(status_code=404, detail="Task not found")

    # Only update fields that were actually sent (not None)
    update_data = task_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(task, field, value)
    task.save()
    return task

@router.delete("/{task_id}", status_code=204)
def delete_task(task_id: int, current_user: User = Depends(get_current_user)):
    try:
        task = Task.get(Task.id == task_id, Task.owner == current_user)
        task.delete_instance()
    except Task.DoesNotExist:
        raise HTTPException(status_code=404, detail="Task not found")        