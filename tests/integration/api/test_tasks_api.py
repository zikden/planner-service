import pytest

from tests.utils.factories import make_task


@pytest.mark.asyncio
async def test_create_task_api(client):
    data = make_task().dict(exclude={"uuid"})
    response = await client.post("/tasks", json=data)
    assert response.status_code == 200
    assert "uuid" in response.json()
