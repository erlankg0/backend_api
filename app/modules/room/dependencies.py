from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from .service import RoomService
from app.shared.database.session import get_session


def get_room_service(
        session: Annotated[AsyncSession, Depends(get_session)],
) -> RoomService:
    return RoomService(session)
