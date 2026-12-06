from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from .service import EmailService
from app.shared.database.session import get_session


def get_email_service(
        session: Annotated[AsyncSession, Depends(get_session)],
) -> EmailService:
    return EmailService(session)
