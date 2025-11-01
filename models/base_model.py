from datetime import datetime
from typing import Optional
from sqlalchemy import TIMESTAMP, Column, text
from sqlmodel import Field, SQLModel
from sqlalchemy import text as sa_text


class TimestampModel(SQLModel):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        sa_column_kwargs={"server_default": sa_text("CURRENT_TIMESTAMP")},
    )
    updated_at: Optional[datetime] = Field(
        default_factory=datetime.utcnow,
        sa_column_kwargs={"onupdate": sa_text("CURRENT_TIMESTAMP")},
    )
