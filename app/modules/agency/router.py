from decimal import Decimal
from typing import Annotated

from fastapi import APIRouter, Depends, Query, Response, status

from app.shared import AgencyType, BaseResponse, Currency, PaymentType
from .dependencies import get_agency_service
from .schemas import AgencyCreate, AgencyResponse, AgencyUpdate
from .service import AgencyQuery, AgencyService

router = APIRouter(prefix="/agency", tags=["agency"])
AgencyServiceDep = Annotated[AgencyService, Depends(get_agency_service)]


@router.post(
    "/",
    response_model=BaseResponse[AgencyResponse],
    status_code=status.HTTP_201_CREATED,
)
async def create_agency(data: AgencyCreate, service: AgencyServiceDep):
    return await service.create(data=data)


@router.get(
    "/",
    response_model=BaseResponse[list[AgencyResponse]],
)
async def list_agencies(
        service: AgencyServiceDep,
        page: int = Query(default=1, ge=1),
        limit: int = Query(default=10, ge=1, le=100),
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
):
    filters: AgencyQuery = {
        "page": page,
        "limit": limit,
        **{
            key: value
            for key, value in {
                "code": code,
                "title": title,
                "agency_type": agency_type,
                "payment_type": payment_type,
                "currency": currency,
                "operator_id": operator_id,
                "is_blacklist": is_blacklist,
                "is_active": is_active,
                "is_internet_agency": is_internet_agency,
                "apply_call_center": apply_call_center,
                "apply_online": apply_online,
                "apply_extra_service": apply_extra_service,
                "credit_limit": credit_limit,
                "commission_rate": commission_rate,
            }.items()
            if value is not None
        },
    }
    return await service.list(query=filters)


@router.get("/{agency_id}", response_model=BaseResponse[AgencyResponse])
async def get_agency(agency_id: str, service: AgencyServiceDep):
    return await service.get(agency_id=agency_id)


@router.patch("/{agency_id}", response_model=BaseResponse[AgencyResponse])
async def update_agency(
        agency_id: str,
        data: AgencyUpdate,
        service: AgencyServiceDep,
):
    return await service.update(agency_id=agency_id, data=data)


@router.delete("/{agency_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_agency(agency_id: str, service: AgencyServiceDep) -> Response:
    await service.delete(agency_id=agency_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
