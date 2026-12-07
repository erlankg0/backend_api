from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from .model import Request
from .schemas import RequestCreate

class RequestRepository:
    session: AsyncSession
    
    def __init__(self, session):
        self.session = session
        
    async def list(self):
        pass
    
    async def get(self, *, id: str):
        stmt = select(Request).where(Request.id == id)
        result = await self.session.scalars(stmt)
        return result.first()
    
    async def create(self, *, value: RequestCreate):
        new_request = Request(**value.model_dump())
        self.session.add(new_request)
        await self.session.flush()
        return new_request