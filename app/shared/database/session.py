from collections.abc import AsyncIterator

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.config import settings

# engine для объект для подключения к базе данных
engine = create_async_engine(settings.DATABASE_URL, echo=True, pool_pre_ping=True)
# echo True будет мне показывать все логи в терминале, Показывает SQL-запросы в терминале.

SessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

# async_sessionmaker фабрика созданий сесиий


async def get_session() -> AsyncIterator[AsyncSession]:
    async with SessionLocal() as session:
        yield session


# тут мы моздаем конутреиую сесиию, yiled что бы предать его потом к endpoit
