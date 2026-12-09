from sqlalchemy.ext.asyncio import AsyncSession

from app.shared import BaseService, QueryParams, BaseResponse
from .repository import OperatorRepository

class OperatorService(BaseService):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session=session)
        self.operator = OperatorRepository(session=session)

    async def list(self, *, query: QueryParams):
        page = query.get("page", 1)
        limit = query.get("limit", 10)
        title = query.get("title")
        offset = (page - 1) * limit

        operators, total = await self.operator.list(
            title=title,
            limit=limit,
            offset=offset,
        )

        return BaseResponse(
            data=operators,
            total=total,
            limit=limit,
            page=page,
        )
