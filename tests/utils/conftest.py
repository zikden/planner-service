from fastapi import FastAPI
from httpx import AsyncClient
from mongomock_motor import AsyncMongoMockClient
import pytest

from src.domain.repositories.api_repositories import TaskRepository
from src.presentation.api.v1.tasks.tasks import get_task_repository, router


@pytest.fixture(scope="session")
def app() -> FastAPI:
    app = FastAPI()
    app.include_router(router)
    return app


@pytest.fixture(scope="function")
def test_db():
    client = AsyncMongoMockClient()
    return client["test_db"]


@pytest.fixture(scope="function")
def test_repo(test_db):
    return TaskRepository(test_db)


@pytest.fixture(scope="function")
async def client(app, test_repo, monkeypatch):
    async def override_get_repo():
        return test_repo

    app.dependency_overrides[get_task_repository] = override_get_repo

    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac
