"""Schemas forked from https://github.com/visini/abstracting-fastapi-services."""
from datetime import datetime
from pydantic import BaseModel, Field

class FooSchema(BaseModel):
    description: str = Field(..., max_length=255)

class FooDB(FooSchema):
    id: int
    created_date: datetime | None = None
