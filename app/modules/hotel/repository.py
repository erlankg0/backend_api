from sqlalchemy import select, func
from sqlalchemy.orm import selectinload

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

        query = select(Hotel).options(
            selectinload(Hotel.rooms),
            selectinload(Hotel.operators),
        ).where(*filters)

        count_stmt = (
            select(func.count())
            .select_from(Hotel)
            .where(*filters)
        )

        query = query.offset(offset).limit(limit)

        result = await self.session.scalars(query)
        total = await self.session.scalar(count_stmt)

        return result.all(), total or 0

    async def get(self, *, _id: str):
        query = (
            select(Hotel)
            .options(
                selectinload(Hotel.rooms),
                selectinload(Hotel.operators),
            )
            .where(Hotel.id == _id)
        )
        result = await self.session.scalars(query)
        return result.first()
