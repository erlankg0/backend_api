from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared import BaseRepository
from .model import Market
from .schemas import MarketCreate, MarketResponse


class MarketRepository(BaseRepository[Market, MarketCreate, MarketResponse]):
    def __init__(self, session: AsyncSession):
        super().__init__(session=session, model=Market)

    async def get(self, *, _id: str) -> Market | None:
        result = await self.session.scalars(
            select(Market).where(Market.id == _id)
        )
        return result.one_or_none()

    async def get_by_name(self, *, title: str):
        result = await self.session.scalars(
            select(Market).where(Market.title == title)
        )
        return result.one_or_none()

    async def get_by_code(self, *, code: str):
        result = await self.session.scalars(
            select(Market).where(Market.code == code)
        )

        return result.one_or_none()

    async def list(
            self,
            *,
            offset: int = 0,
            limit: int = 10,
            title: str | None = None,
            code: str | None = None
    ):
        count_stmt = (
            select(func.count())
            .select_from(Market)
        )
        list_stmt = (
            select(Market)
        )

        if title is not None:
            count_stmt = count_stmt.where(Market.title.ilike(f"%{title}%"))
            list_stmt = list_stmt.where(Market.title.ilike(f"%{title}%"))

        if code is not None:
            count_stmt = count_stmt.where(Market.code.ilike(f"%{code}%"))
            list_stmt = list_stmt.where(Market.code.ilike(f"%{code}%"))

        total = await self.session.scalar(count_stmt)
        result = await self.session.scalars(list_stmt)

        return result.all(), total or 0
