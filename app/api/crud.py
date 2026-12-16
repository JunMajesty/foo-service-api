"""CRUD layer. Added server-side pagination and count()."""
from sqlalchemy import func, select
from app.api.models import FooSchema
from app.db import database, foos

async def post(payload: FooSchema):
    return await database.execute(foos.insert().values(description=payload.description))

async def get(id: int):
    return await database.fetch_one(foos.select().where(id == foos.c.id))

async def get_all(limit: int = 100, offset: int = 0):
    q = foos.select().order_by(foos.c.created_date.desc(), foos.c.id.desc()).limit(limit).offset(offset)
    return await database.fetch_all(q)

async def count():
    return await database.fetch_one(select(func.count()).select_from(foos))

async def put(id: int, payload: FooSchema):
    q = foos.update().where(id == foos.c.id).values(description=payload.description).returning(foos.c.id)
    return await database.execute(q)

async def delete(id: int):
    return await database.execute(foos.delete().where(id == foos.c.id))
