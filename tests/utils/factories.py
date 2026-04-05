import uuid

from src.domain.entities.tasks import TasksEnities


def make_task(title="Task", description="Desc", is_complete=False):
    return TasksEnities(
        title=title,
        description=description,
        is_complete=is_complete,
        uuid=str(uuid.uuid4()),
    )
