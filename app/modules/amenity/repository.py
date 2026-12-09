from sqlalchemy import select, func
from sqlalchemy.orm import selectinload

from app.shared import BaseRepository, BaseResponse
from app.modules.room import Room
from .model import Amenity
from .schemas import AmenityCreate, AmenityResponse
from ...shared.core.repository.repository import ResponseT


class AmenityRepository(BaseRepository[Amenity, AmenityCreate, AmenityResponse]):
    def __init__(self, session):
        super().__init__(session, Amenity)

    async def get(self, *, _id: str):
        stmt = (
            select(Amenity)
            .options(selectinload(Amenity.rooms))
            .where(Amenity.id == _id)
        )
        result = await self.session.scalars(stmt)
        return result.first()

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
