from typing import Annotated

from fastapi import APIRouter, Depends, Query, status

from app.shared import BaseResponse, Currency
from .const import ContractQueryParams
from .dependencies import get_service
from .enum import ContractStatus, BoardType
from .schemas import ContractCreate, ContractResponse
from .service import ContractService

router = APIRouter(prefix="/contract", tags=["contract"])
AgencyServiceDep = Annotated[ContractService, Depends(get_service)]


@router.post(
    "/",
    response_model=BaseResponse[ContractResponse],
    status_code=status.HTTP_201_CREATED,
)
async def create(data: ContractCreate, service: AgencyServiceDep):
    return await service.create(data=data)


@router.get(
    "/",
    response_model=BaseResponse[list[ContractResponse]],
)
async def list(
        service: AgencyServiceDep,
        page: int = Query(default=1, ge=1),
        limit: int = Query(default=10, ge=1, le=100),
        agency_id: str | None = None,
        hotel_id: str | None = None,
        title: str | None = None,
        board: BoardType | None = None,
        currency: Currency | None = None,
        status: ContractStatus | None = None
):
    filters: ContractQueryParams = {
        "page": page,
        "limit": limit,
        "agency_id": agency_id,
        "hotel_id": hotel_id,
        "title": title,
        "board": board,
        "currency": currency,
        "status": status,
    }
    return await service.list(query=filters)


@router.get("/{_id}", response_model=BaseResponse[ContractResponse])
async def get(_id: str, service: AgencyServiceDep):
    return await service.get(_id=_id)
