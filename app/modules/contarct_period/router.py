from typing import Annotated

from fastapi import APIRouter, Depends, status

from app.shared import BaseResponse
from .dependencies import get_service
from .schemas import ContractPeriodCreate, ContractPeriodResponse
from .service import ContractPeriodService

router = APIRouter(prefix="/period", tags=["period"])
AgencyServiceDep = Annotated[ContractPeriodService, Depends(get_service)]


@router.post(
    "/",
    response_model=BaseResponse[ContractPeriodResponse],
    status_code=status.HTTP_201_CREATED,
)
async def create(data: ContractPeriodCreate, service: AgencyServiceDep):
    return await service.create(data=data)


@router.get(
    "/{contract_id}",
    response_model=BaseResponse[list[ContractPeriodResponse]],
)
async def list(
        service: AgencyServiceDep,
        contract_id: str
):
    return await service.get_periods(contract_id=contract_id)


@router.get("/{_id}", response_model=BaseResponse[ContractPeriodResponse])
async def get(_id: str, service: AgencyServiceDep):
    return await service.get(_id=_id)
