from fastapi import HTTPException
from app.services import task_service
from app.schemas.task import TaskCreate, TaskUpdate, TaskOut

##Duvida quanto a semana 4 parte do controller "raise HTTPException(400, "Invalid Data")"
def get_all():
    return task_service.get_all()

def get_one(task_id: int):
    task = task_service.get_one(task_id)
    if not task:
        raise HTTPException(404, "Task not found")
    return task
def create(task: TaskCreate):
    if len(task.title) < 3:
        raise HTTPException(status_code = 400, details = "Title must be at least 3 characters long")
    return task_service.create(task)

def update(task_id: int, data: TaskUpdate):
    updated = task_service.update(task_id, data)
    if not updated:
        raise HTTPException(404, "Task not found")
    return updated

def delete(task_id: int):
    task_service.delete(task_id)
    return {"message": "Task Deleted"}