from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from .service import AmenityService
from app.shared.database.session import get_session


def get_amenity_service(
        session: Annotated[AsyncSession, Depends(get_session)],
) -> AmenityService:
    return AmenityService(session)
