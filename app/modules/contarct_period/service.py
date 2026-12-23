from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared import BaseService, BaseResponse
from .repository import ContractPeriodRepository
from .schemas import ContractPeriodCreate


class ContractPeriodService(BaseService):
    def __init__(self, session: AsyncSession):
        super().__init__(session=session)
        self.period = ContractPeriodRepository(session=session)

    async def get_periods(self, *, contract_id: str):
        periods, total = await self.period.get_periods(contract_id=contract_id)
        if periods is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Contract Not Found")

        return BaseResponse(
            data=periods,
            total=total
        )

    async def create(self, *, data: ContractPeriodCreate):
        return await self._save(lambda: self.period.create(value=data))
