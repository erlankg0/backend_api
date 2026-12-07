from typing import Annotated
from fastapi import APIRouter, Depends, Query, status
from .dependencies import get_amenity_service
from .schemas import AmenityCreate, AmenityResponse
from .service import AmenityService
from app.shared import BaseResponse

router = APIRouter(prefix="/amenity", tags=["amenity"])
ServiceDep = Annotated[AmenityService, Depends(get_amenity_service)]


@router.post("/", response_model=BaseResponse[AmenityResponse], status_code=status.HTTP_201_CREATED)
async def create(data: AmenityCreate, service: ServiceDep):
    return await service.create(data=data)


@router.get(
    "/",
    response_model=BaseResponse[list[AmenityResponse]],
    status_code=status.HTTP_200_OK,
)
async def get_all(
        service: ServiceDep,
        page: int = Query(default=1, ge=1),
        limit: int = Query(default=100, ge=1, le=100),
        title: str | None = Query(default=None),
        room_id: str | None = Query(default=None)
):
    return await service.list(query={
        "limit": limit,
        "title": title,
        "_id": room_id,
        "page": page
    })


@router.get("/{_id}", response_model=BaseResponse[AmenityResponse], status_code=status.HTTP_200_OK)
async def get_email(
        _id: str,
        service: ServiceDep,
):
    return await service.get(_id=_id)
