from sqlalchemy import select, func

from app.shared import BaseRepository
from .model import Hotel
from .schemas import HotelCreate


class HotelRepository(BaseRepository[Hotel, HotelCreate]):
    def __init__(self, session):
        super().__init__(session, Hotel)

    async def get_by_name(self, *, title: str):
        stmt = select(Hotel).where(Hotel.title == title)
        result = await self.session.scalars(stmt)
        return result.first()

    async def list(
            self,
            *,
            offset: int = 0,
            limit: int = 10,
            title: str | None = None,
    ):
        filters = []

        if title:
            filters.append(Hotel.title.ilike(f"%{title}%"))

        count_stmt = select(func.count()).select_from(Hotel)

        if filters:
            count_stmt = count_stmt.where(*filters)

        result = await self.session.scalars(*filters, offset=offset, limit=limit)
        hotels = result.all()
        total = await self.session.scalar(count_stmt)

        return hotels, total or 0
