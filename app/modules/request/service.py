from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException

from app.shared import BaseService, QueryParams, BaseResponse
from .repository import RequestRepository
from .schemas import RequestCreate, RequestResponse


class RequestService(BaseService):
    request: RequestRepository

    def __init__(self, session: AsyncSession):
        super().__init__(session)
        self.request = RequestRepository(session)

    async def create(self, *, data: RequestCreate):
        if await self.request.get_by_name(title=data.title):
            raise HTTPException(
                status_code=409,
                detail=f"Request '{data.title}' already exists",
            )
        request = await self._save(lambda: self.request.create(value=data))
        # The create payload doesn't attach rooms. Build the response explicitly
        # so Pydantic doesn't access the expired ORM relationship after refresh.
        return BaseResponse(
            data=RequestResponse(
                id=request.id,
                title=request.title,
                icon=request.icon,
                rooms=[],
            )
        )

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
