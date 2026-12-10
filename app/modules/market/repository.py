from app.shared import BaseRepository
from sqlalchemy.ext.asyncio import AsyncSession
from .schemas import MarketCreate, MarketResponse
from .model import Market


class MarketRepository(BaseRepository[Market, MarketCreate, MarketResponse]):
    def __init__(self, session: AsyncSession):
        super().__init__(session=session, model=Market)

    async def get(self, *, _id: str):
        return self.session.get(Market, _id)


