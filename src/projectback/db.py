from sqlalchemy.ext.asyncio import ( async_sessionmaker, create_async_engine, AsyncSession)
from sqlalchemy.orm import DeclarativeBase

DB_URL = "sqlite+aiosqlite:///my_project.db"

engine = create_async_engine(DB_URL)

session = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

class Base(DeclarativeBase):
    pass

async def init_db():
    from projectback.models import User, Pet, Article

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)