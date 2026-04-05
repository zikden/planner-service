import os

from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient

load_dotenv()


class MongoDB:
    def __init__(self):
        self.client = None
        self.database = None

    async def connect(self):
        self.client = AsyncIOMotorClient(os.getenv("MONGO_URI"))
        self.database = self.client["Tasks"]
        await self.create_index()

    async def create_index(self):
        pass

    async def close(self):
        if self.client:
            self.client.close()


mongodb = MongoDB()


def get_mongodb():
    return mongodb
