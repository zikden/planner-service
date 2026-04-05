import pytest

from tests.utils.factories import make_task


@pytest.mark.asyncio
async def test_create_and_get_one(test_repo):
    task = make_task("Repo Test")
    created = await test_repo.create(task)
    fetched = await test_repo.get_one(created["uuid"])
    assert fetched["title"] == "Repo Test"
