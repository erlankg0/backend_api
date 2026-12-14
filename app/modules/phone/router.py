from typing import Annotated
from fastapi import APIRouter, Depends, Query, status
from .dependencies import get_phone_service
from .schemas import PhoneCreate, PhoneResponse
from .service import PhoneService
from app.shared import BaseResponse

router = APIRouter(prefix="/phone", tags=["phone"])
ServiceDep = Annotated[PhoneService, Depends(get_phone_service)]


@router.post("/", response_model=BaseResponse[PhoneResponse], status_code=status.HTTP_201_CREATED)
async def create(data: PhoneCreate, service: ServiceDep):
    return await service.create(data=data)


@router.get(
    "/",
    response_model=BaseResponse[list[PhoneResponse]],
    status_code=status.HTTP_200_OK,
)
async def get_all(
    service: ServiceDep,
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=100, ge=1, le=100),
    title: str | None = Query(default=None),
    phone: str | None = Query(default=None),
    category: str | None = Query(default=None),
    _id: str | None = Query(default=None),
):
    return await service.list(
        query={
            "limit": limit,
            "title": title,
            "page": page,
            "phone": phone,
            "_id": _id,
            "category": category,
        }
    )


@router.get("/{_id}", response_model=BaseResponse[PhoneResponse], status_code=status.HTTP_200_OK)
async def get_email(
    _id: str,
    service: ServiceDep,
):
    return await service.get(_id=_id)
