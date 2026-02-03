from collections.abc import AsyncGenerator
import uuid

from sqlalchemy import Column , String ,Text,DateTime, ForeignKey,create_engine
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine,async_sessionmaker
from sqlalchemy.orm import declarative_base, relationship,sessionmaker

DATABASE_URL = "sqlite:///./app.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    bind = engine,
    autoflush = False
)
Base = declarative_base()