from pydantic import BaseModel
from datetime import datetime

class Taskbase(BaseModel):
    title: str

class TaskCreate(Taskbase):
    pass

class TaskUpdate(Taskbase):
    title: str | None = None
    completed: bool | None = None

class TaskOut(Taskbase):
    id: int
    completed: bool
    created_at: datetime