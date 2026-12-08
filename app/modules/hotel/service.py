from sqlalchemy.ext.asyncio import AsyncSession
from app.shared import BaseService, QueryParams, BaseResponse
from .repository import HotelRepository
from .schemas import HotelResponse


class HotelService(BaseService):
    hotels: HotelRepository

    def __init__(self, session: AsyncSession):
        super().__init__(session)
        self.hotels = HotelRepository(session=session)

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
