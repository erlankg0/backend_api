from app.shared import BaseRepository, BaseResponse
from .schemas import EmailCreate, EmailResponse
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from .model import Email


class EmailRepository(BaseRepository[Email, EmailCreate, EmailResponse]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session, Email)

    async def list(
            self,
            *,
            offset: int = 0,
            limit: int = 10,
            email: str | None = None,
            title: str | None = None,
            category: str | None = None,
    ):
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

    async def get_by_email(self, *, email: str) -> Email | None:
        statement = select(Email).where(Email.email == email)
        result = await self.session.scalars(statement)
        return result.one_or_none()

    async def get_by_id(self, *, _id: str) -> BaseResponse[EmailResponse] | None:
        return await self.get(_id=_id)

    async def deactivate(self, *, _id: str) -> EmailResponse | None:
        email = await self.get_by_id(_id=_id)

        if email is None:
            return None

        email.data.is_active = False
        self.session.add(email)
        await self.session.flush()
        return email.data

    async def toggle_primary(self, *, _id: str) -> EmailResponse | None:
        email = await self.get_by_id(_id=_id)

        if email is None:
            return None

        email.is_primary = not email.is_primary
        await self.session.flush()
        return email
