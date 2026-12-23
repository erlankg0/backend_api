from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.shared import BaseRepository
from .model import ContractRoom
from .schemas import ContractRoomCreate, ContractRoomResponse


class ContractRoomRepository(
    BaseRepository[ContractRoom, ContractRoomCreate, ContractRoomResponse]
):
    session: AsyncSession

    def __init__(self, session: AsyncSession):
        super().__init__(session=session, model=ContractRoom)

    async def get_by_id(self, *, _id: str):
        result = await self.session.scalars(
            select(ContractRoom)
            .options(selectinload(ContractRoom.room))
            .where(ContractRoom.id == _id)
        )
        return result.first()

    async def get_by_code(self, *, code: str):
        result = await self.session.scalars(
            select(ContractRoom)
            .options(selectinload(ContractRoom.room))
            .where(ContractRoom.code == code)
        )

        return result.first()

    async def list(
        self,
        *,
        offset: int = 0,
        limit: int = 10,
        title: str | None = None,
        code: str | None = None,
        room_id: str | None = None,
    ):
        filters = []

        if title is not None:
            filters.append(ContractRoom.title.ilike(f"%{title}%"))

        if code is not None:
            filters.append(ContractRoom.code.ilike(f"%{code}%"))

        if room_id is not None:
            filters.append(ContractRoom.room_id == room_id)

        query = (
            select(ContractRoom)
            .options(selectinload(ContractRoom.room))
            .offset(offset=offset)
            .limit(limit=limit)
        )
        count_stmt = select(func.count()).select_from(ContractRoom)
        if filters:
            query = query.where(*filters)
            count_stmt = count_stmt.where(*filters)

        result = await self.session.scalars(query)
        contract_rooms = result.all()
        total = await self.session.scalar(count_stmt)

        return contract_rooms, total or 0
