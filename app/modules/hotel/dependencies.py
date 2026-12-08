from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from .service import HotelService
from app.shared.database.session import get_session


def get_hotel_service(
        session: Annotated[AsyncSession, Depends(get_session)],
) -> HotelService:
    return HotelService(session)
