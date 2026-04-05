from fastapi import APIRouter, Depends, HTTPException

from domain.entities.task_filter import TaskFilter
from domain.entities.tasks import TasksEnities
from domain.repositories.api_repositories import TaskRepository
from infrastructure.database.config.mongodb_settings import (
    MongoDB,
    get_mongodb,
)

router = APIRouter(tags=["Tasks"])


def get_task_repository(db: MongoDB = Depends(get_mongodb)):
    return TaskRepository(db.database)


@router.post("/tasks")
async def create_task(
    task: TasksEnities,
    repository: TaskRepository = Depends(get_task_repository),
):
    return await repository.create(task)


@router.get("/tasks/{uuid}")
async def get_task(
    uuid: str, repository: TaskRepository = Depends(get_task_repository)
):
    task = await repository.get_one(uuid)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.get("/tasks")
async def get_tasks(
    skip: int = 0,
    limit: int = 100,
    repository: TaskRepository = Depends(get_task_repository),
):
    return await repository.get_all(skip=skip, limit=limit)


@router.post("/tasks/filter")
async def filter_tasks(
    filters: TaskFilter,
    repository: TaskRepository = Depends(get_task_repository),
):
    return await repository.get_by_date(filters)


@router.put("/tasks/{uuid}")
async def update_task(
    uuid: str,
    task: TasksEnities,
    repository: TaskRepository = Depends(get_task_repository),
):
    updated_count = await repository.update(uuid, task)
    if updated_count == 0:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task updated successfully"}


@router.delete("/tasks/{uuid}")
async def delete_task(
    uuid: str, repository: TaskRepository = Depends(get_task_repository)
):
    deleted_count = await repository.delete(uuid)
    if deleted_count == 0:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted successfully"}
