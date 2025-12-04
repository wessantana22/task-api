from fastapi import FastAPI
from app.api.routes.task_routes import router as task_router
from app.middlewares.logging import LoggingMiddleware

app = FastAPI(title = "Task API - Week 1")

@app.get("/")
def root():
    return{"message":"API online!"}

app.include_router(task_router)
app.add_middleware(LoggingMiddleware)
