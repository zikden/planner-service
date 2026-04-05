from datetime import datetime

from pydantic import Field

from domain.entities.base import UUIDModelBase


class TasksEnities(UUIDModelBase):
    title: str
    discription: str
    create_at: datetime = Field(default_factory=datetime.utcnow)
    date_complete: datetime
    is_complete: bool
