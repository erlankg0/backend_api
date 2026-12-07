from typing import Sequence

from .schemas import EmailCreate
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from .model import Email


class EmailRepository:
    session: AsyncSession

    def __init__(self, session: AsyncSession):
        self.session = session

    async def list(
            self,
            *,
            offset: int,
            limit: int,
            email: str | None = None,
            title: str | None = None,
            category: str | None = None,
    ) -> tuple[Sequence[Email], int]:
        count_stmt = (
            select(func.count())
            .select_from(Email)
            .where(Email.is_active.is_(True))
        )

        list_stmt = (
            select(Email)
            .where(Email.is_active.is_(True))
        )


        if email is not None:
            count_stmt = count_stmt.where(Email.email == email)
            list_stmt = list_stmt.where(Email.email == email)

        if title is not None:
            count_stmt = count_stmt.where(Email.title == title)
            list_stmt = list_stmt.where(Email.title == title)

        if category is not None:
            count_stmt = count_stmt.where(Email.category == category)
            list_stmt = list_stmt.where(Email.category == category)

        total = await self.session.scalar(count_stmt)

        result = await self.session.scalars(
            list_stmt.offset(offset).limit(limit)
        )

        return result.all(), total or 0

    async def get(self, *, email: str) -> Email | None:
        email = select(Email).where(Email.email == email)
        result = await self.session.scalars(email)
        return result.first()

    async def create(self, value: EmailCreate) -> Email:
        new_email = Email(**value.model_dump())
        self.session.add(new_email)
        await self.session.flush()
        return new_email

    async def get_by_id(self, *, _id: str) -> Email | None:
        stmt = select(Email).where(Email.id == _id)
        result = await self.session.scalars(stmt)
        return result.first()

    async def deactivate(self, *, _id: str) -> Email | None:
        email = await self.get_by_id(_id=_id)

        if email is None:
            return None

        email.is_active = not email.is_active
        await self.session.flush()
        return email

    async def toggle_primary(self, *, _id: str) -> Email | None:
        email = await self.get_by_id(_id=_id)

        if email is None:
            return None

        email.is_primary = not email.is_primary
        await self.session.flush()
        return email
