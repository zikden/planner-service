import pytest


@pytest.mark.asyncio
async def test_task_lifecycle(client):
    task = {
        "title": "End-to-End",
        "description": "Flow test",
        "is_complete": False,
    }
    created = await client.post("/tasks", json=task)
    uuid = created.json()["uuid"]

    update = {"title": "Updated", "description": "Done", "is_complete": True}
    updated = await client.put(f"/tasks/{uuid}", json=update)
    assert updated.status_code == 200

    deleted = await client.delete(f"/tasks/{uuid}")
    assert deleted.status_code == 200
