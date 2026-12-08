from typing import NotRequired

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared import BaseResponse, BaseService, QueryParams

from .repository import RelatedEntityNotFound, RoomRepository
from .schemas import RoomCreate, RoomResponse


class RoomQueryParams(QueryParams):
    hotel_id: NotRequired[str | None]


class RoomService(BaseService):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session)
        self.rooms = RoomRepository(session)

    async def create(self, *, data: RoomCreate) -> BaseResponse[RoomResponse]:
        try:
            created = await self._save(
                lambda: self.rooms.create(value=data)
            )
        except RelatedEntityNotFound as exc:
            raise HTTPException(
                status_code=404,
                detail=str(exc),
            ) from exc

        room = await self.rooms.get(_id=created.id)
        if room is None:
            raise HTTPException(status_code=404, detail="Room not found after creation")
        return BaseResponse(data=room)

    async def get(self, *, _id: str) -> BaseResponse[RoomResponse]:
        room = await self.rooms.get(_id=_id)
        if room is None:
            raise HTTPException(status_code=404, detail="Room not found")
        return BaseResponse(data=room)

    async def list(
            self,
            *,
            query: RoomQueryParams,
    ) -> BaseResponse[list[RoomResponse]]:
        page = query.get("page", 1)
        limit = query.get("limit", 10)
        title = query.get("title")
        hotel_id = query.get("hotel_id")

        rooms, total = await self.rooms.list(
            offset=(page - 1) * limit,
            limit=limit,
            title=title,
            hotel_id=hotel_id,
        )
        return BaseResponse(
            data=rooms,
            total=total,
            limit=limit,
            page=page,
        )
