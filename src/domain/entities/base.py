import uuid

from pydantic import UUID4, BaseModel


class UUIDModelBase(BaseModel):
    """
    Base class for UUID-based models.
    """

    uuid: UUID4

    async def _create_uuid(self):
        self.uuid = uuid.uuid4()
