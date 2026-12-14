from typing import Annotated
from fastapi import APIRouter, Depends, Query, status
from .dependencies import get_operator_service
from .schemas import OperatorCreate, OperatorResponse
from .service import OperatorService
from app.shared import BaseResponse

router = APIRouter(prefix="/operator", tags=["operator"])
ServiceDep = Annotated[OperatorService, Depends(get_operator_service)]


@router.post(
    "/", response_model=BaseResponse[OperatorResponse], status_code=status.HTTP_201_CREATED
)
async def create(data: OperatorCreate, service: ServiceDep):
    return await service.create(data=data)


@router.get(
    "/",
    response_model=BaseResponse[list[OperatorResponse]],
    status_code=status.HTTP_200_OK,
)
async def get_all(
    service: ServiceDep,
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=100, ge=1, le=100),
    title: str | None = Query(default=None),
):
    return await service.list(
        query={
            "limit": limit,
            "title": title,
            "page": page,
            "_id": None,
        }
    )


@router.get("/{_id}", response_model=BaseResponse[OperatorResponse], status_code=status.HTTP_200_OK)
async def get_email(
    _id: str,
    service: ServiceDep,
):
    return await service.get(_id=_id)
