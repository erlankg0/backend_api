from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from .service import OperatorService
from app.shared.database.session import get_session


def get_operator_service(
        session: Annotated[AsyncSession, Depends(get_session)],
) -> OperatorService:
    return OperatorService(session)
