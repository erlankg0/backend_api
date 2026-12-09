from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared import BaseRepository
from .model import Operator
from .schemas import OperatorCreate, OperatorResponse


class OperatorRepository(BaseRepository[Operator, OperatorCreate, OperatorResponse]):
    session: AsyncSession

    def __init__(self, session: AsyncSession):
        super().__init__(session, Operator)

    async def list(
            self,
            *,
            offset: int = 0,
            limit: int = 10,
            title: str | None = None,
    ):
        filters = []

        if title:
            filters.append(Operator.title.ilike(f"%{title}%"))

        query = (
            select(Operator)
            .offset(offset)
            .limit(limit)
        )
        count_stmt = select(func.count()).select_from(Operator)

        if filters:
            query = query.where(*filters)
            count_stmt = count_stmt.where(*filters)

        result = await self.session.scalars(query)
        amenities = result.all()
        total = await self.session.scalar(count_stmt)

        return amenities, total or 0
