from sqlalchemy.ext.asyncio import AsyncSession
from app.shared import BaseService, QueryParams, BaseResponse
from .repository import HotelRepository
from .schemas import HotelResponse, HotelCreate
from fastapi import HTTPException


class HotelService(BaseService):
    hotels: HotelRepository

    def __init__(self, session: AsyncSession):
        super().__init__(session)
        self.hotels = HotelRepository(session=session)

    @staticmethod
    def _to_response(hotel) -> HotelResponse:
        return HotelResponse(
            id=hotel.id,
            title=hotel.title,
            description=hotel.description,
            rooms=[room.id for room in hotel.rooms],
            operators=[operator.id for operator in hotel.operators],
        )

    async def create(self, *, data: HotelCreate):
        if await self.hotels.get_by_name(title=data.title):
            raise HTTPException(
                status_code=409,
                detail=f"Hotel '{data.title}' already exists",
            )
        hotel = await self._save(lambda: self.hotels.create(value=data))
        return BaseResponse(
            data=HotelResponse(
                id=hotel.id,
                title=hotel.title,
                description=hotel.description,
                rooms=[],
                operators=[],
            ),
        )

    async def get(self, *, _id: str):
        hotel = await self.hotels.get(_id=_id)
        if hotel is None:
            raise HTTPException(status_code=404, detail="Hotel not found")
        return BaseResponse(data=hotel)

    async def list(self, *, query: QueryParams) -> BaseResponse[list[HotelResponse]]:
        page = query.get("page", 1)
        limit = query.get("limit", 10)
        title = query.get("title")

        offset = (page - 1) * limit

        hotels, total = await self.hotels.list(
            offset=offset, limit=limit, title=title
        )

        return BaseResponse(
            data=hotels,
            page=page,
            limit=limit,
            total=total
        )
