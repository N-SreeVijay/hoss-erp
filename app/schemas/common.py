from datetime import datetime

from pydantic import BaseModel


class MessageOut(BaseModel):
    message: str


class TimestampedOut(BaseModel):
    id: int
    created_at: datetime
