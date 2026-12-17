from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared import BaseService, BaseResponse
from .const import OccupancyQueryParams
from .repository import OccupancyRepository
from .schemas import OccupancyCreate


class OccupancyService(BaseService):

    def __init__(self, session: AsyncSession):
        super().__init__(session=session)
        self.occupancy = OccupancyRepository(session)

    async def create(self, *, data: OccupancyCreate):
        existing = await self.occupancy.get_by_name(title=data.title)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Размещение с таким названием уже существует"
            )
        result = await self._save(lambda: self.occupancy.create(value=data))

        return BaseResponse(
            data=result
        )

    async def list(self, *, query: OccupancyQueryParams):
        page = query.get("page", 1)
        limit = query.get("limit", 10)

        offset = (page - 1) * limit

        filters = {
            "title": query.get("title"),
            "adults": query.get("adults"),
            "children": query.get("children"),
            "babies": query.get("babies"),
        }

        filters = {
            key: value
            for key, value in filters.items()
            if value is not None
        }

        occupancies, total = await self.occupancy.list(
            offset=offset,
            limit=limit,
            **filters
        )

        return BaseResponse(
            data=occupancies,
            total=total,
            page=page,
            limit=limit
        )
