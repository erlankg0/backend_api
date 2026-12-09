from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from .repository import AmenityRepository
from .schemas import AmenityCreate, AmenityResponse
from app.shared import BaseResponse, BaseService, QueryParams


class AmenityService(BaseService):
    amenities: AmenityRepository

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session)
        self.amenities = AmenityRepository(session=session)

    async def list(self, *, query: QueryParams):
        page = query.get("page", 1)
        limit = query.get("limit", 10)
        title = query.get("title")
        room_id = query.get("_id")

        offset = (page - 1) * limit

        amenities, total = await self.amenities.list(
            offset=offset,
            limit=limit,
            title=title,
            room_id=room_id,
        )

        return BaseResponse(
            data=amenities,
            total=total,
            limit=limit,
            page=page,
        )

    async def get(self, *, _id: str) -> BaseResponse[BaseResponse[AmenityResponse]]:
        amenity = await self.amenities.get(_id=_id)
        if amenity is None:
            raise HTTPException(status_code=404, detail="Amenity not found")
        return BaseResponse(data=amenity)

    async def create(self, *, data: AmenityCreate) -> BaseResponse[AmenityResponse]:
        if await self.amenities.get_by_name(title=data.title):
            raise HTTPException(
                status_code=409,
                detail=f"Amenity '{data.title}' already exists",
            )

        amenity = await self._save(
            lambda: self.amenities.create(value=data)
        )
        return BaseResponse(
            data=AmenityResponse(
                id=amenity.id,
                title=amenity.title,
                icon=amenity.icon,
                rooms=[],
            )
        )
