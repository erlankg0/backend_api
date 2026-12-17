from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.shared import BaseRepository
from .model import Occupancy
from .schemas import OccupancyResponse, OccupancyCreate


class OccupancyRepository(BaseRepository[Occupancy, OccupancyCreate, OccupancyResponse]):
    def __init__(self, session: AsyncSession):
        super().__init__(session=session, model=Occupancy)

    async def list(
            self,
            *,
            offset: int = 0,
            limit: int = 10,
            title: str | None = None,
            adults: int | None = None,
            children: int | None = None,
            babies: int | None = None
    ):
        filters = [
            expression
            for value, expression in (
                (title, Occupancy.title.ilike(f"%{title}%")),
                (adults, Occupancy.adults == adults),
                (children, Occupancy.children == children),
                (babies, Occupancy.babies == babies)
            )
            if value is not None
        ]

        statement = select(Occupancy).options(selectinload(Occupancy.occupancy_rules))
        count_statement = select(func.count()).select_from(Occupancy)

        statement = statement.where(*filters)
        count_statement = count_statement.where(*filters)

        result = await self.session.scalars(statement.offset(offset).limit(limit))
        total = await self.session.scalar(count_statement)
        return result.all(), total or 0

    async def get_by_id(self, *, _id: str):
        statement = select(Occupancy).where(Occupancy.id == _id)
        result = await self.session.scalars(statement)
        return result.one_or_none()
