from sqlalchemy import select, func

from app.shared import BaseRepository
from .model import Hotel
from .schemas import HotelCreate, HotelResponse


class HotelRepository(BaseRepository[Hotel, HotelCreate, HotelResponse]):
    def __init__(self, session):
        super().__init__(session, Hotel)

    async def create(self, *, value: HotelCreate):
        hotel = Hotel(**value.model_dump())
        self.session.add(hotel)
        await self.session.flush()
        return hotel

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
