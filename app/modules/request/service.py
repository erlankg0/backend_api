from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException

from app.modules.request import Request
from app.shared import BaseService, QueryParams, BaseResponse
from .repository import RequestRepository
from .schemas import RequestCreate


class RequestService(BaseService):
    request: RequestRepository

    def __init__(self, session: AsyncSession):
        super().__init__(session)
        self.request = RequestRepository(session)

    async def create(self, *, data: RequestCreate) -> BaseResponse[Request]:
        created = await self._save(
            lambda: self.request.create(value=data)
        )
        request = await self.request.get(_id=created.id)
        if request is None:
            raise HTTPException(status_code=404, detail="Request not found after creation")
        return BaseResponse(data=request)

    async def get(self, *, _id: str) -> BaseResponse[Request]:
        request = await self.request.get(_id=_id)
        if request is None:
            raise HTTPException(status_code=404, detail="Request not found")
        return BaseResponse(data=request)

    async def list(self, *, query: QueryParams):
        page = query.get("page", 1)
        limit = query.get("limit", 10)
        title = query.get("title")
        _id = query.get("_id")

        offset = (page - 1) * limit

        requests, total = await self.request.list(
            offset=offset,
            limit=limit,
            title=title,
            room_id=_id,
        )

        return BaseResponse(
            data=requests,
            total=total,
            limit=limit,
            page=page,
        )
