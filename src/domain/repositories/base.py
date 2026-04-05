from abc import ABC, abstractmethod


class BaseRepositories(ABC):

    @abstractmethod
    async def create(self): ...

    @abstractmethod
    async def get_one(self, uuid): ...

    @abstractmethod
    async def get_all(self, skip: int = 0, limit: int = 100): ...

    @abstractmethod
    async def update(self, uuid): ...

    @abstractmethod
    async def delete(self, uuid): ...
