from fastapi import APIRouter
from app.controllers import task_controller

router = APIRouter(prefix = "/tasks", tags = ["tasks"])

router.get("/", response_model = list[task_controller.TaskOut])(task_controller.get_all)
router.get("/{task_id}", response_model = task_controller.TaskOut)(task_controller.get_one)
router.post("/", response_model = task_controller.TaskOut)(task_controller.create)
router.put("/{task_id}", response_model = task_controller.TaskOut)(task_controller.update)
router.delete("/{task_id}")(task_controller.delete)