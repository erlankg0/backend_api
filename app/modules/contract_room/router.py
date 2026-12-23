from typing import Annotated

from fastapi import APIRouter, Depends, Query, Response, status

from app.shared import BaseResponse
from .dependencies import get_service
from .schemas import ContractRoomCreate, ContractRoomResponse
from .service import ContractRoomService

router = APIRouter(prefix="/contract_room", tags=["contract_room"])
ServiceDep = Annotated[ContractRoomService, Depends(get_service)]


@router.post(
    "/",
    response_model=BaseResponse[ContractRoomResponse],
    status_code=status.HTTP_201_CREATED,
)
async def create(data: ContractRoomCreate, service: ServiceDep):
    return await service.create(data=data)


@router.get(
    "/",
    response_model=BaseResponse[list[ContractRoomResponse]],
    status_code=status.HTTP_200_OK,
)
async def get_all(
    service: ServiceDep,
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=100, ge=1, le=100),
    title: str | None = Query(default=None),
    code: str | None = Query(default=None),
    room_id: str | None = Query(default=None),
):
    return await service.list(
        query={
            "limit": limit,
            "title": title,
            "room_id": room_id,
            "page": page,
            "code": code,
        }
    )


@router.get("/{_id}", response_model=BaseResponse[ContractRoomResponse])
async def get(_id: str, service: ServiceDep):
    return await service.get(_id=_id)


@router.delete("/{_id}", status_code=status.HTTP_204_NO_CONTENT)
async def _delete(_id: str, service: ServiceDep) -> Response:
    await service.remove(_id=_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
