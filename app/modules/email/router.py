from typing import Annotated
from fastapi import APIRouter, Depends, Query, status
from .dependencies import get_email_service
from .schemas import EmailCreate, EmailResponse
from .service import EmailService
from app.shared import BaseResponse

router = APIRouter(prefix="/email", tags=["email"])
EmailServiceDep = Annotated[EmailService, Depends(get_email_service)]


@router.post("/", response_model=BaseResponse[EmailResponse], status_code=status.HTTP_201_CREATED)
async def create(data: EmailCreate, service: EmailServiceDep):
    return await service.create(data)


@router.get(
    "/",
    response_model=BaseResponse[list[EmailResponse]],
    status_code=status.HTTP_200_OK,
)
async def get_all(
    service: EmailServiceDep,
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=100, ge=1, le=100),
    email: str | None = None,
    title: str | None = None,
    category: str | None = None,
):
    return await service.list(
        query={
            "page": page,
            "limit": limit,
            "email": email,
            "title": title,
            "category": category,
            "_id": None,
        }
    )


@router.get("/{_id}", response_model=BaseResponse[EmailResponse], status_code=status.HTTP_200_OK)
async def get_email(
    _id: str,
    service: EmailServiceDep,
):
    return await service.get(_id=_id)


@router.delete(
    "/deactivate/{_id}",
    response_model=BaseResponse[EmailResponse],
    status_code=status.HTTP_202_ACCEPTED,
)
async def deactivate(
    _id: str,
    service: EmailServiceDep,
):
    return await service.deactivate(_id=_id)


@router.post(
    "/toggle/{_id}", response_model=BaseResponse[EmailResponse], status_code=status.HTTP_200_OK
)
async def toggle(
    _id: str,
    service: EmailServiceDep,
):
    return await service.toggle(_id=_id)
