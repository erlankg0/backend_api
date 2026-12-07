from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from .repository import AmenityRepository
from .model import Amenity
from .schemas import AmenityCreate, AmenityResponse
from app.shared import BaseResponse, BaseService


class AmenityService(BaseService):
    amenities: AmenityRepository

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session)
        self.amenities = AmenityRepository(session=session)

    async def list(self, *, page: int, limit: int, title: str | None, room_id: str | None):
        offset = (page - 1) * limit
        amenities, total = await self.amenities.list(limit=limit, offset=offset, title=title, room_id=room_id)

        return BaseResponse(
            limit=limit,
            page=page,
            data=amenities,
            total=total
        )

    async def get(self, id: str) -> BaseResponse[Amenity]:
        amenity = await self.amenities.get(id=id)
        if amenity is None:
            raise HTTPException(status_code=404, detail="Amenity not found")
        return BaseResponse(
            data=amenity
        )

    async def create(self, *, data: AmenityCreate) -> BaseResponse[AmenityResponse]:
        if await self.amenities.get_by_name(title=data.title):
            raise HTTPException(status_code=400, detail=f"Amenity: {data.title} already exists")
        amenity = await self._save(lambda: self.amenities.create(value=data))
        return BaseResponse(data=amenity)
