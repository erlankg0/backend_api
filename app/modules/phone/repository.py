from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.shared import BaseRepository
from .model import Phone
from .schemas import PhoneCreate, PhoneResponse


class PhoneRepository(BaseRepository[Phone, PhoneCreate, PhoneResponse]):
    session: AsyncSession

    def __init__(self, session: AsyncSession):
        super().__init__(session, Phone)

    async def get_by_name(self, title: str) -> Phone | None:
        phone = select(Phone).where(Phone.title == title)
        result = await self.session.scalars(phone)
        return result.one_or_none()

    async def get_by_phone(self, phone: str) -> Phone | None:
        statement = select(Phone).where(Phone.phone == phone)
        result = await self.session.scalars(statement)
        return result.one_or_none()

    async def list(
            self,
            *,
            offset: int = 0,
            limit: int = 10,
            title: str | None = None,
            phone: str | None = None,
            category: str | None = None,
    ):
        filters = []

        if title:
            filters.append(Phone.title.ilike(f"%{title}%"))

        if phone:
            filters.append(Phone.phone.ilike(f"%{phone}%"))

        if category:
            filters.append(Phone.category == category)

        count_stmt = select(func.count()).select_from(Phone)
        stmt = select(Phone)

        if filters:
            count_stmt = count_stmt.where(*filters)
            stmt = stmt.where(*filters)

        stmt = stmt.offset(offset).limit(limit)

        result = await self.session.scalars(stmt)
        phones = result.all()
        total = await self.session.scalar(count_stmt)

        return phones, total or 0
