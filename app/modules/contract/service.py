from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared import BaseService, BaseResponse
from .const import ContractQueryParams
from .repository import ContractRepository
from .schemas import ContractCreate


class ContractService(BaseService):
    def __init__(self, session: AsyncSession):
        super().__init__(session=session)
        self.contract = ContractRepository(session=session)

    async def get(self, *, _id: str):
        result = await self.contract.get_by_id(_id=_id)
        if result is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Contract Not Found")
        return BaseResponse(
            data=result
        )

    async def list(self, *, query: ContractQueryParams):
        page = query.get("page", 1)
        limit = query.get("limit", 10)

        offset = (page - 1) * limit

        filters = {
            "title": query.get("title"),
            "agency_id": query.get("agency_id"),
            "hotel_id": query.get("hotel_id"),
            "board": query.get("board"),
            "currency": query.get("currency"),
            "status": query.get("status"),
        }

        filters = {
            key: value
            for key, value in filters.items()
            if value is not None
        }

        contracts, total = await self.contract.list(
            offset=offset, limit=limit, **filters
        )

        return BaseResponse(
            data=contracts,
            page=page,
            limit=limit,
            total=total
        )

    async def create(self, *, data: ContractCreate):
        if await self.contract.get_by_name(title=data.title):
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Already created")
        result = await self._save(lambda: self.contract.create(value=data))
        return BaseResponse(
            data=result
        )
