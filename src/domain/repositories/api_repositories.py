from typing import List
import uuid

from domain.entities.task_filter import TaskFilter
from domain.entities.tasks import TasksEnities


class TaskRepository:
    def __init__(self, db):
        self.db = db
        self.collection = self.db["tasks"]

    async def create(self, task: TasksEnities):
        task_dict = task.dict()
        task_dict["uuid"] = str(uuid.uuid4())
        result = await self.collection.insert_one(task_dict)
        return {**task_dict, "_id": str(result.inserted_id)}

    async def get_one(self, uuid: str):
        task = await self.collection.find_one({"uuid": uuid})
        if task:
            task["_id"] = str(task["_id"])
            return task
        return None

    async def get_all(self, skip: int = 0, limit: int = 100) -> List[dict]:
        tasks = []
        async for task in self.collection.find().skip(skip).limit(limit):
            task["_id"] = str(task["_id"])
            tasks.append(task)
        return tasks

    async def update(self, uuid: str, task: TasksEnities):
        result = await self.collection.update_one(
            {"uuid": uuid}, {"$set": task.model_dump()}
        )
        return result.modified_count

    async def delete(self, uuid: str):
        result = await self.collection.delete_one({"uuid": uuid})
        return result.deleted_count

    async def get_by_date(self, filters: TaskFilter) -> List[dict]:
        query: dict = {}
        if filters.date_from or filters.date_to:
            query["create_at"] = {}
            if filters.date_from:
                query["create_at"]["$gte"] = filters.date_from
            if filters.date_to:
                query["create_at"]["$lte"] = filters.date_to

        if filters.is_complete is not None:
            query["is_complete"] = filters.is_complete

        tasks = []
        async for task in self.collection.find(query):
            task["_id"] = str(task["_id"])
            tasks.append(task)
        return tasks
