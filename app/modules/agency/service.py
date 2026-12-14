from decimal import Decimal
from typing import TypedDict

from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.operator.model import Operator
from app.modules.operator.schemas import OperatorResponse
from app.shared import (
    AgencyType,
    BaseResponse,
    BaseService,
    Currency,
    PaymentType,
)
from .model import Agency
from .repository import AgencyRepository
from .schemas import AgencyCreate, AgencyResponse, AgencyUpdate


class AgencyQuery(TypedDict, total=False):
    page: int
    limit: int
    code: str
    title: str
    agency_type: AgencyType
    payment_type: PaymentType
    currency: Currency
    operator_id: str
    is_blacklist: bool
    is_active: bool
    is_internet_agency: bool
    apply_call_center: bool
    apply_online: bool
    apply_extra_service: bool
    credit_limit: Decimal
    commission_rate: Decimal


class AgencyService(BaseService):
    def __init__(self, session: AsyncSession):
        super().__init__(session)
        self.agencies = AgencyRepository(session)

    @staticmethod
    def _response(agency: Agency, operator: Operator | None = None) -> AgencyResponse:
        operator = operator or agency.operator
        return AgencyResponse(
            id=agency.id,
            title=agency.title,
            code=agency.code,
            agencyType=agency.agencyType,
            currency=agency.currency,
            paymentType=agency.paymentType,
            is_blacklist=agency.is_blacklist,
            is_active=agency.is_active,
            is_internet_agency=agency.is_internet_agency,
            apply_call_center=agency.apply_call_center,
            apply_online=agency.apply_online,
            apply_extra_service=agency.apply_extra_service,
            operator=OperatorResponse(
                id=operator.id,
                title=operator.title,
                hotels=[],
                emails=[],
            ),
            credit_limit=agency.credit_limit,
            commission_rate=agency.commission_rate,
        )

    async def create(self, *, data: AgencyCreate) -> BaseResponse:
        if await self.agencies.get_by_name(title=data.title):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT, detail="Agency title already exists"
            )
        if await self.agencies.get_by_code(data.code):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT, detail="Agency code already exists"
            )

        operator = await self.session.get(Operator, data.operator_id)
        if operator is None:
            raise HTTPException(status_code=404, detail="Operator not found")

        agency = Agency(**data.model_dump(exclude={"operator_id"}), operator=operator)
        try:
            self.session.add(agency)
            await self.session.commit()
            await self.session.refresh(agency)
        except IntegrityError as exc:
            await self.session.rollback()
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT, detail="Agency already exists"
            ) from exc

        return BaseResponse(data=self._response(agency, operator))

    async def get(self, *, agency_id: str) -> BaseResponse:
        agency = await self.agencies.get_by_id(agency_id)
        if agency is None:
            raise HTTPException(status_code=404, detail="Agency not found")
        return BaseResponse(data=self._response(agency))

    async def list(self, *, query: AgencyQuery) -> BaseResponse:
        page = max(query.get("page", 1), 1)
        limit = min(max(query.get("limit", 10), 1), 100)
        filter_names = (
            "code",
            "title",
            "agency_type",
            "payment_type",
            "currency",
            "operator_id",
            "is_blacklist",
            "is_active",
            "is_internet_agency",
            "apply_call_center",
            "apply_online",
            "apply_extra_service",
            "credit_limit",
            "commission_rate",
        )
        filters = {name: query.get(name) for name in filter_names}
        agencies, total = await self.agencies.list(
            offset=(page - 1) * limit,
            limit=limit,
            **filters,
        )
        return BaseResponse(
            data=[self._response(agency) for agency in agencies],
            total=total,
            limit=limit,
            page=page,
        )

    async def update(self, *, agency_id: str, data: AgencyUpdate) -> BaseResponse:
        agency = await self.agencies.get_by_id(agency_id)
        if agency is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Agency not found")

        values = data.model_dump(exclude_unset=True)
        for field, getter, message in (
            ("title", self.agencies.get_by_name, "Agency title already exists"),
            ("code", self.agencies.get_by_code, "Agency code already exists"),
        ):
            if values.get(field) is not None:
                existing = (
                    await getter(values[field])
                    if field == "code"
                    else await getter(title=values[field])
                )
                if existing is not None and existing.id != agency.id:
                    raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=message)

        operator = agency.operator
        operator_id = values.pop("operator_id", None)
        if operator_id is not None:
            operator = await self.session.get(Operator, operator_id)
            if operator is None:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND, detail="Operator not found"
                )
            agency.operator = operator

        try:
            updated = await self.agencies.update(entity=agency, values=values)
            await self.session.commit()
            await self.session.refresh(updated)
        except IntegrityError as exc:
            await self.session.rollback()
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Agency conflicts with an existing record",
            ) from exc

        return BaseResponse(data=self._response(updated, operator))

    async def delete(self, *, agency_id: str) -> None:
        agency = await self.agencies.get_by_id(agency_id)
        if agency is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Agency not found")
        try:
            await self.agencies.delete(entity=agency)
            await self.session.commit()
        except IntegrityError as exc:
            await self.session.rollback()
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT, detail="Agency could not be deleted"
            ) from exc
