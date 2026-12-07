from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from .service import RequestService
from app.shared.database.session import get_session


def get_request_service(
        session: Annotated[AsyncSession, Depends(get_session)],
) -> RequestService:
    return RequestService(session)
