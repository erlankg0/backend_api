from fastapi import HTTPException, IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from .repository import AmenityRepository
from .schemas import AmenityCreate
from app.shared import BaseResponse

class AmenityService:
    session: AsyncSession
    
    def __init__(self, session: AsyncSession):
        self.session = session;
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
        
    async def get(self, id: str):
        amenity = await self.amenities.get(id=id)
        if amenity is None:
            raise HTTPException(status_code=404, detail="Amenity not found")
        return BaseResponse(
            data=amenity
        )
        
    async def create(self, *, data: AmenityCreate):
        if await self.amenities.get_by_name(title=data.title):
            raise HTTPException(status_code=400, detail=f"Amemity: {data.title} already exists")
        return await self._save(lambda: self.amenities.create(value=data))
        
    async def _save(self, operation):
        try:
            result = operation()
            if hasattr(result, '__await__'):
                result = await result
            await self.session.commit()
            await self.session.refresh(result)
            return result
        except IntegrityError as exc:
            await self.session.rollback()
            raise HTTPException(
                status_code=409,
                detail="Email or username is already in use",
            ) from exc
    