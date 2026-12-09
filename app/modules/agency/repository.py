from sqlalchemy.ext.asyncio import AsyncSession

from app.shared import BaseRepository
from .schemas import AgencyCreate, AgencyResponse
from .model import Agency


class AgencyRepository(BaseRepository[Agency, AgencyCreate, AgencyResponse]):
    session: AsyncSession

    def __init__(self, session: AsyncSession):
        super().__init__(session=session, model=Agency)

    async def list(
            self,
            *,
            offset: int = 0,
            limit: int = 10,
            code: int | None = None,
            is_blacklist: bool | None = None,
            is_internet_agency: bool | None = None,
            apply_call_center: bool | None = None,
            apply_online: bool | None = None,
            apply_extra_service: bool | None = None,
            operator_id: str | None = None,
            currency: str | None = None,
            credit_limit: int | None = None,
            commission_rate: int | None = None
    ) -> tuple[list[AgencyResponse], int]:
        pass
