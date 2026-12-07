from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from sqlalchemy.orm import selectinload

from app.shared import BaseRepository
from app.modules.room import Room
from .model import Request
from .schemas import RequestCreate


class RequestRepository(BaseRepository[Request, RequestCreate]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session, Request)

    async def get(self, *, _id: str) -> Request | None:
        statement = (
            select(Request)
            .options(selectinload(Request.rooms))
            .where(Request.id == _id)
        )
        result = await self.session.scalars(statement)
        return result.first()

    async def create(self, *, value: RequestCreate) -> Request:
        new_request = Request(**value.model_dump(), rooms=[])
        self.session.add(new_request)
        await self.session.flush()
        return new_request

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
            filters.append(Request.title.ilike(f"%{title}%"))

        if room_id:
            filters.append(Request.rooms.any(Room.id == room_id))

        query = (
            select(Request)
            .options(selectinload(Request.rooms))
            .offset(offset)
            .limit(limit)
        )
        count_stmt = select(func.count()).select_from(Request)

        if filters:
            query = query.where(*filters)
            count_stmt = count_stmt.where(*filters)

        result = await self.session.scalars(query)
        amenities = result.all()
        total = await self.session.scalar(count_stmt)

        return amenities, total or 0
