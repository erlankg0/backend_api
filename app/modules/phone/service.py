from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared import BaseService, QueryParams, BaseResponse
from .repository import PhoneRepository
from .schemas import PhoneResponse, PhoneCreate


class PhoneQueryParams(QueryParams):
    phone: str | None
    category: str | None


class PhoneService(BaseService):
    phones: PhoneRepository

    def __init__(self, session: AsyncSession):
        super().__init__(session)
        self.phones = PhoneRepository(session=session)

    async def get(self, _id: str) -> BaseResponse[BaseResponse[PhoneResponse]]:
        phone = await self.phones.get(_id=_id)
        if phone is None:
            raise HTTPException(status_code=404, detail="Phone not found")
        return BaseResponse(data=phone)

    async def create(self, data: PhoneCreate) -> BaseResponse[PhoneResponse]:
        if await self.phones.get_by_phone(data.phone):
            raise HTTPException(status_code=409, detail="Phone already exists")
        phone = await self._save(lambda: self.phones.create(value=data))
        return BaseResponse(data=phone)

    async def list(self, *, query: PhoneQueryParams) -> BaseResponse[list[PhoneResponse]]:
        page = query.get("page", 1)
        limit = query.get("limit", 10)
        title = query.get("title")
        phone = query.get("phone")
        category = query.get("category")

        offset = (page - 1) * limit

        phones, total = await self.phones.list(
            offset=offset, limit=limit, title=title, phone=phone, category=category
        )

        return BaseResponse(
            data=phones,
            page=page,
            limit=limit,
            total=total
        )
