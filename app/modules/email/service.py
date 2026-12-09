from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared import BaseResponse, BaseService, QueryParams

from .repository import EmailRepository
from .schemas import EmailCreate, EmailResponse


class EmailQueryParams(QueryParams):
    email: str | None
    category: str | None


class EmailService(BaseService):
    emails: EmailRepository

    def __init__(self, session: AsyncSession):
        super().__init__(session)
        self.emails = EmailRepository(session)

    async def create(self, data: EmailCreate):
        if await self.emails.get_by_email(email=str(data.email)):
            raise HTTPException(status_code=409, detail="Email already exists")
        email = await self._save(lambda: self.emails.create(value=data))
        return BaseResponse(data=EmailResponse.model_validate(email))

    async def get(self, _id: str) -> BaseResponse[EmailResponse]:
        email = await self.emails.get_by_id(_id=_id)
        if email is None:
            raise HTTPException(status_code=404, detail="Email not found")

        return BaseResponse(data=email)

    async def list(self, *, query: EmailQueryParams):
        page = query.get("page", 1)
        limit = query.get("limit", 10)
        title = query.get("title")
        category = query.get("category")
        email = query.get("email")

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

    async def deactivate(self, *, _id: str) -> BaseResponse[EmailResponse]:
        email = await self.emails.get_by_id(_id=_id)
        if email is None:
            raise HTTPException(status_code=404, detail="Email not found")

        await self._save(lambda: self.emails.deactivate(_id=_id))
        return BaseResponse(data=email)

    async def toggle(self, *, _id: str):
        email = await self.emails.get_by_id(_id=_id)
        if email is None:
            raise HTTPException(status_code=404, detail="Email not found")
        updated = await self._save(lambda: self.emails.toggle_primary(_id=_id))
        return BaseResponse(data=updated)
