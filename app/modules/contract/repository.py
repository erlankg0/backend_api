from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared import BaseRepository, Currency

from .enum import ContractStatus, BoardType
from .model import Contract
from .schemas import ContractCreate, ContractResponse


class ContractRepository(BaseRepository[Contract, ContractCreate, ContractResponse]):
    def __init__(self, session: AsyncSession):
        super().__init__(session=session, model=Contract)

    async def get_by_id(self, *, _id: str):
        result = await self.session.scalars(
            select(Contract).where(Contract.id == _id)
        )

        return result.one_or_none()

    async def get_by_name(self, *, title: str):
        result = await self.session.scalars(
            select(Contract).where(Contract.title == title)
        )

        return result.one_or_none()

    async def list(
            self,
            *,
            offset: int = 0,
            limit: int = 10,
            agency_id: str | None = None,
            hotel_id: str | None = None,
            title: str | None = None,
            status: ContractStatus | None = None,
            board: BoardType | None = None,
            currency: Currency | None = None,
    ):
        filters = [
            expression
            for value, expression in (
                (title, Contract.title.ilike(f"%{title}%")),
                (agency_id, Contract.agency_id == agency_id),
                (hotel_id, Contract.hotel_id == hotel_id),
                (status, Contract.status == status),
                (board, Contract.board_type == board),
                (currency, Contract.currency == currency),
            )
            if value is not None and expression is not None
        ]

        query = select(Contract).offset(offset=offset).limit(limit=limit)
        count_stmt = select(func.count()).select_from(Contract)

        if filters:
            count_stmt = count_stmt.where(*filters)
            query = query.where(*filters)

        result = await self.session.scalars(query)
        total = await self.session.scalar(count_stmt)

        contracts = result.all()

        return contracts, total or 0
