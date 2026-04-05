from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class TaskFilter(BaseModel):
    date_from: Optional[datetime] = Field(None, description="Начальная дата")
    date_to: Optional[datetime] = Field(None, description="Конечная дата")
    is_complete: Optional[bool] = None
