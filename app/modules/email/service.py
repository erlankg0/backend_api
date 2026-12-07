from typing import Optional

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared import BaseResponse, BaseService

from .repository import EmailRepository
from .schemas import EmailCreate
from .model import Email


class EmailService(BaseService):
    emails: EmailRepository

    def __init__(self, session: AsyncSession):
        super().__init__(session)
        self.emails = EmailRepository(session)

    async def create(self, data: EmailCreate):
        if await self.emails.get(email=str(data.email)):
            raise HTTPException(status_code=400, detail="Email already exists")
        return await self._save(lambda: self.emails.create(data))

    async def get(self, id: str) -> BaseResponse[Email]:
        email = await self.emails.get_by_id(id=id)
        if email is None:
            raise HTTPException(status_code=404, detail="Email not found")

        return BaseResponse(data=email)

    async def list(
            self,
            *,
            page: int,
            limit: int,
            email: Optional[str],
            title: Optional[str],
            category: Optional[str],
    ):
        offset = (page - 1) * limit

        emails, total = await self.emails.list(
            offset=offset,
            limit=limit,
            email=email,
            title=title,
            category=category,
        )

        return BaseResponse(
            data=emails,
            total=total,
            limit=limit,
            page=page
        )

    async def deactivate(self, *, id: str) -> BaseResponse[Email]:
        email = await self.emails.get_by_id(id=id)
        if email is None:
            raise HTTPException(status_code=404, detail="Email not found")

        await self._save(lambda: self.emails.deactivate(id=id))
        return BaseResponse(data=email)

    async def toggle(self, *, id: str):
        email = await self.emails.get_by_id(id=id)
        if email is None:
            raise HTTPException(status_code=404, detail="Email not found")
        return await self._save(lambda: self.emails.toggle_primary(id=id))
