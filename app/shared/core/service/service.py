from typing import TypeVar

from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

CreateSchema = TypeVar("CreateSchema")
Q = TypeVar("Q")


class BaseService:
    session: AsyncSession

    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get(self, *, _id: str):
        pass

    async def list(self, *, query: Q):
        raise NotImplementedError

    async def create(self, *, data: CreateSchema):
        raise NotImplementedError

    async def _save(self, operation):
        try:
            result = operation()
            if hasattr(result, "__await__"):
                result = await result
            await self.session.commit()
            await self.session.refresh(result)
            return result
        except IntegrityError as exc:
            await self.session.rollback()
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="A record with these values already exists or violates a database constraint",
            ) from exc

    async def _delete(self, operation, *, conflict_detail: str = "Record could not be deleted"):
        try:
            result = operation()
            if hasattr(result, "__await__"):
                await result
            await self.session.commit()
        except IntegrityError as exc:
            await self.session.rollback()
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=conflict_detail,
            ) from exc
