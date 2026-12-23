import secrets
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status

from app.config import settings
from app.modules.users.dependencies import get_user_service
from app.modules.users.model import Role, User
from app.modules.users.schemas import (
    AuthLoginResponse,
    AuthTokenResponse,
    UserCreate,
    UserLogin,
    UserRegister,
    UserResponse,
    UserUpdate,
)
from app.modules.users.security import get_current_admin, get_current_user
from app.modules.users.service import UserService


router = APIRouter(prefix="/users", tags=["users"])
auth_router = APIRouter(prefix="/auth", tags=["auth"])
UserServiceDep = Annotated[UserService, Depends(get_user_service)]
CurrentUserDep = Annotated[User, Depends(get_current_user)]
AdminDep = Annotated[User, Depends(get_current_admin)]


@auth_router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(data: UserRegister, service: UserServiceDep):
    user = await service.create(UserCreate.model_validate(data.model_dump()))
    return UserResponse.model_validate(user)


@auth_router.post("/login", response_model=AuthLoginResponse)
async def login(data: UserLogin, service: UserServiceDep, response: Response):
    token_data: AuthTokenResponse = await service.login(
        email=str(data.email), password=data.password
    )
    csrf_token = secrets.token_urlsafe(32)
    response.set_cookie(
        key="access_token",
        value=token_data.access_token,
        max_age=token_data.expires_in,
        path="/api/v1",
        secure=settings.secure_cookies,
        httponly=True,
        samesite="lax",
    )
    response.set_cookie(
        key="csrf_token",
        value=csrf_token,
        max_age=token_data.expires_in,
        path="/api/v1",
        secure=settings.secure_cookies,
        httponly=False,
        samesite="lax",
    )
    return AuthLoginResponse(
        csrf_token=csrf_token,
        expires_in=token_data.expires_in,
        user=token_data.user,
    )


@auth_router.get("/me", response_model=UserResponse)
async def get_me(current_user: CurrentUserDep):
    return UserResponse.model_validate(current_user)


@auth_router.post("/logout-all", status_code=status.HTTP_204_NO_CONTENT)
async def logout_all(current_user: CurrentUserDep, service: UserServiceDep) -> Response:
    await service.logout_all(user_id=current_user.id)
    response = Response(status_code=status.HTTP_204_NO_CONTENT)
    response.delete_cookie(
        "access_token",
        path="/api/v1",
        secure=settings.secure_cookies,
        httponly=True,
        samesite="lax",
    )
    response.delete_cookie(
        "csrf_token",
        path="/api/v1",
        secure=settings.secure_cookies,
        httponly=False,
        samesite="lax",
    )
    return response


@router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(data: UserCreate, service: UserServiceDep, _: AdminDep):
    return await service.create(data)


@router.get("", response_model=list[UserResponse])
async def list_users(
        service: UserServiceDep,
        _: AdminDep,
        offset: int = Query(default=0, ge=0),
        limit: int = Query(default=100, ge=1, le=100),
):
    return await service.list(offset=offset, limit=limit)


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: str, service: UserServiceDep, current_user: CurrentUserDep):
    if current_user.id != user_id and current_user.role != Role.ADMIN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not allowed")
    return await service.get(user_id)


@router.patch("/{user_id}", response_model=UserResponse)
async def update_user(
        user_id: str,
        data: UserUpdate,
        service: UserServiceDep,
        current_user: CurrentUserDep,
):
    if current_user.id != user_id and current_user.role != Role.ADMIN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not allowed")
    return await service.update(user_id, data)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: str, service: UserServiceDep, current_user: AdminDep) -> Response:
    await service.delete(user_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
