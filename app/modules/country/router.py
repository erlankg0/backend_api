from typing import Annotated
from fastapi import APIRouter, Depends, status

from app.shared import BaseResponse
from .dependencies import get_service
from .service import CountryService
from .schemas import CountryResponse, CountryCreate

router = APIRouter(
    prefix="/country",
    tags=["country"],
)

ServiceDep = Annotated[CountryService, Depends(get_service)]


@router.get("/", response_model=BaseResponse[list[CountryResponse]], status_code=status.HTTP_200_OK)
async def get_all(
        service: ServiceDep,
        title: str | None = None,
        code: str | None = None,
        page: int = 1, limit: int = 10,
        market_id: str | None = None,
):
    return await service.list(query={
        "page": page,
        "limit": limit,
        "title": title,
        "code": code,
        "_id": market_id
    })


@router.post("/", response_model=BaseResponse[CountryResponse], status_code=status.HTTP_201_CREATED)
async def create(
        data: CountryCreate,
        service: ServiceDep,
):
    return await service.create(data=data)


@router.get("/{_id}", response_model=BaseResponse[CountryResponse], status_code=status.HTTP_200_OK)
async def get_one(
        _id: str,
        service: ServiceDep,
):
    return await service.get(_id=_id)
