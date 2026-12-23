from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared import BaseService, BaseResponse, QueryParams
from .repository import MarketRepository
from .schemas import MarketCreate


class MarketQuery(QueryParams):
    code: str | None


class MarketService(BaseService):
    market: MarketRepository

    def __init__(self, session: AsyncSession):
        super().__init__(session)
        self.market = MarketRepository(session)

    async def create(self, *, data: MarketCreate):
        if await self.market.get_by_name(title=data.title):
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Already existing")
        if await self.market.get_by_code(code=data.code):
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Already existing")
        try:
            result = await self._save(lambda: self.market.create(value=data))
        except ValueError as exc:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=str(exc),
            ) from exc
        result = await self.market.get(_id=result.id)
        return BaseResponse(data=result)

    async def remove(self, *, _id: str):
        market = await self.market.get(_id=_id)
        if market is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Market not found")
        try:
            await self.market.delete(entity=market)
            await self.session.commit()
        except IntegrityError as ext:
            await self.session.rollback()
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT, detail="Market could not be deleted"
            ) from ext

    async def list(self, *, query: MarketQuery):
        title = query.get("title")
        _code = query.get("code")
        page = query.get("page", 1)
        _limit = query.get("limit", 10)
        offset = (page - 1) * _limit

        markets, total = await self.market.list(
            offset=offset, limit=_limit, title=title, code=_code
        )
        return BaseResponse(
            data=markets,
            total=total,
            limit=_limit,
            page=page,
        )

    async def get(self, *, _id: str):
        result = await self.market.get(_id=_id)
        if result is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Market not found")
        return BaseResponse(data=result)
