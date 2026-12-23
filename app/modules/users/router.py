import secrets
from typing import Annotated

from fastapi import APIRouter, Depends, Header, HTTPException, Query, Request, Response, status

from app.config import settings
from app.modules.users.dependencies import get_user_service
from app.modules.users.model import Role, User
from app.modules.users.schemas import (
    AuthLoginResponse,
    AuthRefreshResponse,
    AuthTokenResponse,
    UserCreate,
    UserEnvelope,
    UserLogin,
    UserRegister,
    UserResponse,
    UserUpdate,
)
from app.modules.users.security import get_current_admin, get_current_user, validate_csrf
from app.modules.users.service import UserService


router = APIRouter(prefix="/users", tags=["users"])
auth_router = APIRouter(prefix="/auth", tags=["auth"])
UserServiceDep = Annotated[UserService, Depends(get_user_service)]
CurrentUserDep = Annotated[User, Depends(get_current_user)]
AdminDep = Annotated[User, Depends(get_current_admin)]


def _set_auth_cookies(response: Response, token_data: AuthTokenResponse, csrf_token: str) -> None:
    common = {
        "path": "/api/v1",
        "secure": settings.secure_cookies,
        "samesite": settings.cookie_samesite,
    }
    response.set_cookie(
        key="accessToken",
        value=token_data.access_token,
        max_age=token_data.expires_in,
        httponly=True,
        **common,
    )
    response.set_cookie(
        key="refreshToken",
        value=token_data.refresh_token,
        max_age=settings.JWT_REFRESH_TOKEN_EXPIRE_DAYS * 24 * 60 * 60,
        httponly=True,
        **common,
    )
    response.set_cookie(
        key="csrfToken",
        value=csrf_token,
        max_age=settings.JWT_REFRESH_TOKEN_EXPIRE_DAYS * 24 * 60 * 60,
        httponly=False,
        **common,
    )


def _clear_auth_cookies(response: Response) -> None:
    common = {
        "path": "/api/v1",
        "secure": settings.secure_cookies,
        "samesite": settings.cookie_samesite,
    }
    response.delete_cookie("accessToken", httponly=True, **common)
    response.delete_cookie("refreshToken", httponly=True, **common)
    response.delete_cookie("csrfToken", httponly=False, **common)


@auth_router.post("/register", response_model=UserEnvelope, status_code=status.HTTP_201_CREATED)
async def register(data: UserRegister, service: UserServiceDep):
    user = await service.create(UserCreate.model_validate(data.model_dump()))
    return UserEnvelope(data=UserResponse.model_validate(user))


@auth_router.post("/login", response_model=AuthLoginResponse)
async def login(data: UserLogin, service: UserServiceDep, response: Response):
    token_data: AuthTokenResponse = await service.login(
        email=str(data.email), password=data.password
    )
    csrf_token = secrets.token_urlsafe(32)
    _set_auth_cookies(response, token_data, csrf_token)
    return AuthLoginResponse(
        csrf_token=csrf_token,
        expires_in=token_data.expires_in,
        data=token_data.user,
    )


@auth_router.post("/refresh", response_model=AuthRefreshResponse)
async def refresh(
    request: Request,
    response: Response,
    service: UserServiceDep,
    csrf_header: str | None = Header(default=None, alias="X-CSRF-Token"),
):
    refresh_token = request.cookies.get("refreshToken")
    if refresh_token is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Refresh token not found",
            headers={"WWW-Authenticate": "Bearer"},
        )
    validate_csrf(request=request, csrf_header=csrf_header)
    token_data = await service.refresh(refresh_token=refresh_token)
    csrf_token = request.cookies.get("csrfToken") or secrets.token_urlsafe(32)
    _set_auth_cookies(response, token_data, csrf_token)
    return AuthRefreshResponse(
        message="Tokens refreshed successfully",
        csrf_token=csrf_token,
        expires_in=token_data.expires_in,
    )


@auth_router.get("/me", response_model=UserEnvelope)
async def get_me(current_user: CurrentUserDep):
    return UserEnvelope(data=UserResponse.model_validate(current_user))


@auth_router.post("/logout", status_code=status.HTTP_200_OK)
async def logout(
    request: Request,
    response: Response,
    service: UserServiceDep,
    csrf_header: str | None = Header(default=None, alias="X-CSRF-Token"),
):
    refresh_token = request.cookies.get("refreshToken")
    if refresh_token is not None:
        validate_csrf(request=request, csrf_header=csrf_header)
        await service.logout_by_refresh_token(refresh_token=refresh_token)
    _clear_auth_cookies(response)
    return {"message": "Logged out successfully"}


@auth_router.post("/logout-all", status_code=status.HTTP_204_NO_CONTENT)
async def logout_all(current_user: CurrentUserDep, service: UserServiceDep) -> Response:
    await service.logout_all(user_id=current_user.id)
    response = Response(status_code=status.HTTP_204_NO_CONTENT)
    _clear_auth_cookies(response)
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
