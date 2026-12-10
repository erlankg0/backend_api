from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.shared import BaseRepository
from .schemas import CountryCreate, CountryResponse
from .model import Country


class CountryRepository(BaseRepository[Country, CountryCreate, CountryResponse]):
    def __init__(self, session: AsyncSession):
        super().__init__(session=session, model=Country)

    async def get_by_name(self, *, title: str) -> Country | None:
        result = await self.session.scalars(
            select(Country).where(Country.title == title)
        )
        return result.one_or_none()

    async def get_by_code(self, code: str) -> Country | None:
        result = await self.session.scalars(
            select(Country).where(Country.code == code)
        )
        return result.one_or_none()

    async def list(
            self,
            *,
            offset: int = 0,
            limit: int = 10,
            title: str | None = None,
            code: str | None = None,
            market_id: str | None = None,
    ):
        count_stmt = (
            select(func.count())
            .select_from(Country)
        )

        list_stmt = (
            select(Country)
        )

        if title:
            count_stmt = count_stmt.where(Country.title == title)
            list_stmt = list_stmt.where(Country.title == title)
        if code:
            count_stmt = count_stmt.where(Country.code == code)
            list_stmt = list_stmt.where(Country.code == code)

        if market_id:
            count_stmt = count_stmt.where(Country.market_id == market_id)
            list_stmt = list_stmt.where(Country.market_id == market_id)

        total = await self.session.scalar(count_stmt)

        result = await self.session.scalars(
            list_stmt.offset(offset).limit(limit)
        )

        return result.all(), total or 0
