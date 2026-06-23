from fastapi import Depends
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.ext.asyncio import AsyncSession, AsyncAttrs, create_async_engine, async_sessionmaker
from src.core.config import settings


engine = create_async_engine(
    url = settings.DATABASE_URL
)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
    )

class Base(AsyncAttrs, DeclarativeBase):
    pass