from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from sqlalchemy.orm import selectinload

from app.modules.room import Room
from .model import Amenity
from .schemas import AmenityCreate


class AmenityRepository:
    session: AsyncSession

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get(self, *, _id: str) -> Amenity | None:
        stmt = select(Amenity).where(Amenity.id == _id)
        result = await self.session.scalars(stmt)
        return result.first()

    async def get_by_name(self, *, title: str):
        stmt = select(Amenity).where(Amenity.title == title)
        result = await self.session.scalars(stmt)
        return result.first()

    async def create(self, *, value: AmenityCreate) -> Amenity:
        new_amenity = Amenity(**value.model_dump())
        self.session.add(new_amenity)
        await self.session.flush()
        return new_amenity

    async def list(
            self,
            *,
            offset: int = 0,
            limit: int = 10,
            title: str | None = None,
            room_id: str | None = None,
    ):
        filters = []

        if title:
            filters.append(Amenity.title.ilike(f"%{title}%"))

        if room_id:
            filters.append(Amenity.rooms.any(Room.id == room_id))

        query = (
            select(Amenity)
            .options(selectinload(Amenity.rooms))
            .offset(offset)
            .limit(limit)
        )
        count_stmt = select(func.count()).select_from(Amenity)

        if filters:
            query = query.where(*filters)
            count_stmt = count_stmt.where(*filters)

        result = await self.session.scalars(query)
        amenities = result.all()
        total = await self.session.scalar(count_stmt)

        return amenities, total or 0
