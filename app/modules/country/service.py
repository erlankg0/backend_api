from app.shared import BaseService, BaseResponse, QueryParams
from sqlalchemy.ext.asyncio import AsyncSession
from .repository import CountryRepository
from .schemas import CountryCreate
from fastapi import HTTPException, status


class CountryQuery(QueryParams):
    code: str | None


class CountryService(BaseService):
    country: CountryRepository

    def __init__(self, session: AsyncSession):
        super().__init__(session)
        self.country = CountryRepository(session)

    async def create(self, *, data: CountryCreate):
        if await self.country.get_by_name(title=data.title):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT, detail="Country already exists"
            )
        if await self.country.get_by_code(code=data.code):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT, detail="Country already exists"
            )
        result = await self._save(lambda: self.country.create(value=data))
        return BaseResponse(data=result)

    async def get(self, *, _id: str):
        return await self.country.get(_id=_id)

    async def list(self, *, query: CountryQuery):
        title = query.get("title")
        code = query.get("code")
        page = query.get("page", 1)
        limit = query.get("limit", 10)
        market_id = query.get("_id")

        offset = (page - 1) * limit

        countries, total = await self.country.list(
            limit=limit, offset=offset, title=title, code=code, market_id=market_id
        )

        return BaseResponse(
            data=countries,
            total=total,
            page=page,
            limit=limit,
        )
