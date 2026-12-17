from typing import Annotated

from fastapi import APIRouter, Depends, Query, status

from app.shared import BaseResponse
from .const import OccupancyQueryParams
from .dependencies import get_service
from .schemas import OccupancyCreate, OccupancyResponse
from .service import OccupancyService

router = APIRouter(prefix="/occupancy", tags=["occupancy"])
AgencyServiceDep = Annotated[OccupancyService, Depends(get_service)]


@router.post(
    "/",
    response_model=BaseResponse[OccupancyResponse],
    status_code=status.HTTP_201_CREATED,
)
async def create(data: OccupancyCreate, service: AgencyServiceDep):
    return await service.create(data=data)


@router.get(
    "/",
    response_model=BaseResponse[list[OccupancyResponse]],
)
async def list(
        service: AgencyServiceDep,
        page: int = Query(default=1, ge=1),
        limit: int = Query(default=10, ge=1, le=100),
        title: str | None = None,
        adults: int | None = None,
        children: int | None = None,
        babies: int | None = None,
):
    filters: OccupancyQueryParams = {
        "page": page,
        "limit": limit,
        "title": title,
        "adults": adults,
        "children": children,
        "babies": babies,
    }
    return await service.list(query=filters)


@router.get("/{_id}", response_model=BaseResponse[OccupancyResponse])
async def get(_id: str, service: AgencyServiceDep):
    return await service.get(_id=_id)
