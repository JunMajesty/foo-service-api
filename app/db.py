"""DB layer forked from https://github.com/visini/abstracting-fastapi-services.

Upstream author: visini. License: MIT (see LICENSE).
Upstream used SQLAlchemy service layer, example model Foo(description, public); this fork uses
SQLite + aiosqlite so it runs locally with no external dependencies.
"""
import os
from databases import Database
from sqlalchemy import Column, DateTime, Index, Integer, MetaData, String, Table, create_engine, func

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./app.db")
database = Database(DATABASE_URL)
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
metadata = MetaData()

foos = Table(
    "foos", metadata,
    Column("id", Integer, primary_key=True),
    Column("description", String(255), nullable=False),
    Column("created_date", DateTime, default=func.now(), nullable=False),
    Index("ix_foos_created_date", "created_date"),
)
