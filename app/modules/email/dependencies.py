from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared.database.session import get_session
from .service import EmailService

def get_email_service(
        session: Annotated[AsyncSession, Depends(get_session)],
) -> EmailService:
    return EmailService(session)
