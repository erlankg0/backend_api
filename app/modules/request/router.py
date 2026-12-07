from typing import Annotated
from fastapi import APIRouter, Depends, Query, status
from .dependencies import get_request_service
from .schemas import RequestCreate, RequestResponse
from .service import RequestService
from app.shared import BaseResponse

router = APIRouter(prefix="/request", tags=["request"])
ServiceDep = Annotated[RequestService, Depends(get_request_service)]


@router.post("/", response_model=BaseResponse[RequestResponse], status_code=status.HTTP_201_CREATED)
async def create(data: RequestCreate, service: ServiceDep):
    return await service.create(data=data)


@router.get(
    "/",
    response_model=BaseResponse[list[RequestResponse]],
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


@router.get("/{_id}", response_model=BaseResponse[RequestResponse], status_code=status.HTTP_200_OK)
async def get_by_id(
        _id: str,
        service: ServiceDep,
):
    return await service.get(_id=_id)
