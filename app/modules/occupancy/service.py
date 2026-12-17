from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared import BaseService, BaseResponse
from .const import OccupancyQueryParams
from .repository import OccupancyRepository
from .schemas import OccupancyCreate


class OccupancyService(BaseService):

    def __init__(self, session: AsyncSession):
        super().__init__(session=session)
        self.occupancy = OccupancyRepository(session)

    async def list(self, *, query: OccupancyQueryParams):
        page = query.get("page", 1)
        limit = query.get("limit", 10)

        offset = (page - 1) * limit

        filters = {
            "title": query.get("title", None),
            "adults": query.get("adults", None),
            "children": query.get("children", None),
            "babies": query.get("babies", None),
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

    async def remove(self, *, _id: str):
        existing = await self.occupancy.get_by_id(_id=_id)
        if existing is None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Размещение с таким названием не существует"
            )
        try:
            await self.occupancy.delete(entity=existing)
            await self.session.commit()
        except IntegrityError as exc:
            await self.session.rollback()
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT, detail="Agency could not be deleted"
            ) from exc
