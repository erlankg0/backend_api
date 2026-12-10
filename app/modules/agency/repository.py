from decimal import Decimal

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.shared import BaseRepository, Currency, PaymentType, AgencyType
from .model import Agency
from .schemas import AgencyCreate, AgencyResponse


class AgencyRepository(BaseRepository[Agency, AgencyCreate, AgencyResponse]):
    session: AsyncSession

    def __init__(self, session: AsyncSession):
        super().__init__(session=session, model=Agency)

    async def get_by_id(self, agency_id: str) -> Agency | None:
        result = await self.session.scalars(
            select(Agency)
            .options(selectinload(Agency.operator))
            .where(Agency.id == agency_id)
        )
        return result.one_or_none()

    async def get_by_code(self, code: str) -> Agency | None:
        result = await self.session.scalars(
            select(Agency).where(Agency.code == code)
        )
        return result.one_or_none()

    async def list(
        self,
        *,
        offset: int = 0,
        limit: int = 10,
        code: str | None = None,
        title: str | None = None,
        agency_type: AgencyType | None = None,
        payment_type: PaymentType | None = None,
        currency: Currency | None = None,
        operator_id: str | None = None,
        is_blacklist: bool | None = None,
        is_active: bool | None = None,
        is_internet_agency: bool | None = None,
        apply_call_center: bool | None = None,
        apply_online: bool | None = None,
        apply_extra_service: bool | None = None,
        credit_limit: Decimal | None = None,
        commission_rate: Decimal | None = None,
    ) :
        filters = [
            expression
            for value, expression in (
                (title, Agency.title.ilike(f"%{title}%")),
                (code, Agency.code == code),
                (agency_type, Agency.agencyType == agency_type),
                (payment_type, Agency.paymentType == payment_type),
                (currency, Agency.currency == currency),
                (operator_id, Agency.operator_id == operator_id),
                (is_blacklist, Agency.is_blacklist == is_blacklist),
                (is_active, Agency.is_active == is_active),
                (is_internet_agency, Agency.is_internet_agency == is_internet_agency),
                (apply_call_center, Agency.apply_call_center == apply_call_center),
                (apply_online, Agency.apply_online == apply_online),
                (apply_extra_service, Agency.apply_extra_service == apply_extra_service),
                (credit_limit, Agency.credit_limit == credit_limit),
                (commission_rate, Agency.commission_rate == commission_rate),
            )
            if value is not None
        ]

        statement = select(Agency).options(selectinload(Agency.operator))
        count_statement = select(func.count()).select_from(Agency)
        statement = statement.where(*filters)
        count_statement = count_statement.where(*filters)

        result = await self.session.scalars(
            statement.offset(offset).limit(limit)
        )
        total = await self.session.scalar(count_statement)
        return list(result.all()), total or 0
