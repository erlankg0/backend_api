import secrets
from datetime import UTC, datetime, timedelta
from typing import Annotated

import jwt
from fastapi import Depends, Header, HTTPException, Request, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import settings
from app.shared.database.session import get_session


JWT_ALGORITHM = "HS256"
JWT_ISSUER = "utopia-pms-api"
bearer_scheme = HTTPBearer(auto_error=False)
CSRF_SAFE_METHODS = {"GET", "HEAD", "OPTIONS", "TRACE"}


def create_access_token(*, user_id: str, token_version: int) -> tuple[str, int]:
    expires_in = settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES * 60
    now = datetime.now(UTC)
    payload = {
        "sub": user_id,
        "ver": token_version,
        "iss": JWT_ISSUER,
        "iat": now,
        "exp": now + timedelta(seconds=expires_in),
    }
    token = jwt.encode(payload, settings.JWT_SECRET, algorithm=JWT_ALGORITHM)
    return token, expires_in


async def get_current_user(
    request: Request,
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer_scheme)],
    session: Annotated[AsyncSession, Depends(get_session)],
    csrf_header: Annotated[str | None, Header(alias="X-CSRF-Token")] = None,
):
    unauthorized = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or expired access token",
        headers={"WWW-Authenticate": "Bearer"},
    )
    cookie_token = request.cookies.get("accessToken") or request.cookies.get("access_token")
    using_cookie = credentials is None and cookie_token is not None
    token = credentials.credentials if credentials is not None else cookie_token
    if token is None:
        raise unauthorized

    if using_cookie:
        validate_csrf(request=request, csrf_header=csrf_header)

    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET,
            algorithms=[JWT_ALGORITHM],
            issuer=JWT_ISSUER,
            options={"require": ["exp", "iat", "sub", "ver", "iss"]},
        )
        user_id = payload["sub"]
        token_version = payload["ver"]
        if not isinstance(user_id, str) or type(token_version) is not int:
            raise unauthorized
    except jwt.InvalidTokenError as exc:
        raise unauthorized from exc

    from app.modules.users.model import User

    user = await session.get(User, user_id)
    if user is None or user.token_version != token_version:
        raise unauthorized
    return user


def validate_csrf(*, request: Request, csrf_header: str | None) -> None:
    if request.method in CSRF_SAFE_METHODS:
        return
    csrf_cookie = request.cookies.get("csrfToken") or request.cookies.get("csrf_token")
    if (
        csrf_cookie is None
        or csrf_header is None
        or not csrf_header.isascii()
        or not secrets.compare_digest(csrf_cookie, csrf_header)
    ):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="CSRF token is missing or invalid",
        )


async def get_current_admin(
    current_user=Depends(get_current_user),
):
    from app.modules.users.model import Role

    if current_user.role != Role.ADMIN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Admin access required")
    return current_user
