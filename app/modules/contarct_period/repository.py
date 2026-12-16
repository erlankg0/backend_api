from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared import BaseRepository
from app.modules.contract.model import Contract

from .model import ContractPeriod
from .schemas import ContractPeriodCreate, ContractPeriodResponse


class ContractPeriodRepository(
    BaseRepository[ContractPeriod, ContractPeriodCreate, ContractPeriodResponse]
):
    def __init__(self, session: AsyncSession):
        super().__init__(session=session, model=ContractPeriod)

    async def get_periods(self, *, contract_id: str):
        contract_exists = await self.session.scalar(
            select(Contract.id).where(Contract.id == contract_id)
        )

        if not contract_exists:
            return None

        stmt = select(ContractPeriod).where(
            ContractPeriod.contract_id == contract_id
        )

        count_stmt = (
            select(func.count())
            .select_from(ContractPeriod)
            .where(ContractPeriod. contract_id== contract_id)
        )

        periods = await self.session.scalars(stmt)
        total = await self.session.scalar(count_stmt)

        return periods.all(), total or 0
