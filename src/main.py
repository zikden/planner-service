from contextlib import asynccontextmanager

from fastapi import FastAPI
import uvicorn

from infrastructure.database.config.mongodb_settings import mongodb
from presentation.api.v1.first.first import router as test_router
from presentation.api.v1.tasks.tasks import router as task_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await mongodb.connect()
    yield
    await mongodb.close()


app = FastAPI(
    title="ToDo",
    docs_url="/api/docs",
    version="0.0.1",
    debug=True,
    lifespan=lifespan,
)

app.include_router(test_router, prefix="/test")
app.include_router(task_router, prefix="/tasks")


if __name__ == "__main__":
    uvicorn.run(
        "main:app", host="0.0.0.0", port=8001, log_level="info", reload=True
    )
