from typing import Annotated
from fastapi import APIRouter, Depends, status

from app.shared import BaseResponse
from .dependencies import get_service
from .service import MarketService
from .schemas import MarketResponse, MarketCreate

router = APIRouter(
    prefix="/market",
    tags=["market"],
)

ServiceDep = Annotated[MarketService, Depends(get_service)]


@router.get("/", response_model=BaseResponse[list[MarketResponse]], status_code=status.HTTP_200_OK)
async def get_all(
        service: ServiceDep,
        title: str | None = None,
        code: str | None = None,
        page: int = 1, limit: int = 10,
):
    return await service.list(query={
        "page": page,
        "limit": limit,
        "title": title,
        "code": code,
        "_id": None
    })


@router.post("/", response_model=BaseResponse[MarketResponse], status_code=status.HTTP_201_CREATED)
async def create(
        data: MarketCreate,
        service: ServiceDep,
):
    return await service.create(data=data)


@router.get("/{_id}", response_model=BaseResponse[MarketResponse], status_code=status.HTTP_200_OK)
async def get_one(
        _id: str,
        service: ServiceDep,
):
    return await service.get(_id=_id)

@router.delete("/{_id}", status_code=status.HTTP_200_OK)
async def get_one(
        _id: str,
        service: ServiceDep,
):
    return await service.remove(_id=_id)
