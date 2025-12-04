from app.schemas.task import TaskCreate, TaskUpdate
from datetime import datetime

tasks = []
id_counter = 1

def get_all():
    return tasks

def get_one(task_id: int):
    return next((t for t in tasks if t["id"] == task_id), None)

def create(data: TaskCreate):
    global id_counter
    new_task = {
        "id": id_counter,
        "title": data.title,
        "completed": False,
        "created_at": datetime.utcnow()
    }
    id_counter += 1
    tasks.append(new_task)
    return new_task

def update(task_id: int, data: TaskUpdate):
    task = get_one(task_id)
    if not task:
        return None
    if data.title is not None:
        task["title"] = data.title
    if data.completed is not None:
        task["completed"] = data.completed
    return task

def delete(task_id: int):
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]