from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from src.config import settings

engine = create_async_engine(settings.DATABASE_URL,echo=True)

SessionLocal = async_sessionmaker(engine,expire_on_complete=False,classs=AsyncSession)

async def get_session() -> AsyncSession:
    async with SessionLocal() as session:
        try:
            yield session
        except Exception as e:
            await session.rollback()
            raise
        finally:
            await session.close()