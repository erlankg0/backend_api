from typing import Annotated, Optional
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
        email: Optional[str] = Query(default=None),
        title: Optional[str] = Query(default=None),
        category: Optional[str] = Query(default=None),
):
    return await service.list(page=page, limit=limit, email=email, title=title, category=category)


@router.get("/{id}", response_model=BaseResponse[EmailResponse], status_code=status.HTTP_200_OK)
async def get_email(
        id: str,
        service: EmailServiceDep,
):
    return await service.get(id=id)


@router.delete("/deactivate/{id}", response_model=BaseResponse[EmailResponse], status_code=status.HTTP_202_ACCEPTED)
async def deactivate(
        id: str,
        service: EmailServiceDep,
):
    return await service.deactivate(id=id)


@router.post("/toggle/{id}", response_model=BaseResponse[EmailResponse], status_code=status.HTTP_200_OK)
async def toggle(
        id: str,
        service: EmailServiceDep,
):
    return await service.toggle(id=id)
