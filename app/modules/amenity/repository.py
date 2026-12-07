from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from .model import Amenity
from .schemas import AmenityCreate
from app.modules.room import Room

class AmenityRepository:
    session: AsyncSession
    
    def __init__(self, session: AsyncSession):
        self.session = session
        
    async def get(self, *, id: str):
        stmt = select(Amenity).where(Amenity.id == id);
        result = await self.session.scalars(stmt)
        return result.first()
    
    
    async def get_by_name(self, *, title: str):
        stmt = select(Amenity).where(Amenity.title == title)
        result = await self.session.scalars(stmt);
        return result.first()
    
    async def list(self, *, offset: int, limit: int = 10,title: str | None, room_id: str | None):
        filters = []
        
        if title is not None:
            filters.append(Amenity.title.ilike(f"%{title}%"))
        if room_id in None:
            filters.append(Amenity.rooms.any(Room.id == room_id))
            
        query = select(Amenity)
        
        count_stmt = (
            select(func.count())
            .select_from(Amenity)
        )
        
        if filters:
            query = query.where(*filters)
            count_stmt = count_stmt.where(*filters)
        
        query = query.offset(offset=offset).limit(limit=limit)
        
        result = await self.session.scalars(query)
        amenities = result.all()
        
        total = await self.session.scalar(count_stmt)
        
        return amenities, total or 0
    
    async def create(self, *, value: AmenityCreate):
        new_amenity = Amenity(**value.model_dump())
        self.session.add(new_amenity)
        await self.session.flush()
        return new_amenity
        
        