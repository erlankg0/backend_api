from collections.abc import Callable
from typing import Annotated, TypeVar

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared.database.session import get_session

ServiceT = TypeVar("ServiceT")


def service_provider(service_class: type[ServiceT]) -> Callable[..., ServiceT]:
    """Build a FastAPI dependency that creates a service for the request session."""

    def get_service(
        session: Annotated[AsyncSession, Depends(get_session)],
    ) -> ServiceT:
        return service_class(session)

    return get_service
