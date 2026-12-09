from argon2 import PasswordHasher
from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from .repository import UserRepository
from .schemas import UserCreate, UserUpdate

password_hasher = PasswordHasher()


class UserService:
    users: UserRepository
    session: AsyncSession

    def __init__(self, session: AsyncSession) -> None:
        self.users = UserRepository(session=session)
        self.session = session

    async def create(self, data: UserCreate):
        if await self.users.get_by_email(str(data.email)):
            raise HTTPException(status_code=409, detail="Email is already registered")
        if data.username and await self.users.get_by_username(data.username):
            raise HTTPException(status_code=409, detail="Username is already taken")
        values = data.model_dump(exclude={"password"})
        values["email"] = str(data.email)
        values["passwordHash"] = password_hasher.hash(data.password)
        return await self._save(lambda: self.users.create(**values))

    async def list(self, *, offset: int = 0, limit: int = 100):
        return await self.users.list(offset=offset, limit=limit)

    async def get(self, user_id: str):
        user = await self.users.get_by_id(user_id)
        if user is None:
            raise HTTPException(status_code=404, detail="User not found")
        return user

    async def update(self, user_id: str, data: UserUpdate):
        user = await self.get(user_id)
        values = data.model_dump(exclude_unset=True)
        if "email" in values and values["email"] is not None:
            values["email"] = str(values["email"])
            existing = await self.users.get_by_email(values["email"])
            if existing and existing.id != user_id:
                raise HTTPException(status_code=409, detail="Email is already registered")
        if values.get("username"):
            existing = await self.users.get_by_username(values["username"])
            if existing and existing.id != user_id:
                raise HTTPException(status_code=409, detail="Username is already taken")

        for field, value in values.items():
            setattr(user, field, value)
        return await self._save(lambda: user)

    async def delete(self, user_id: str) -> None:
        user = await self.get(user_id)
        try:
            await self.users.delete(user)
            await self.session.commit()
        except IntegrityError as exc:
            await self.session.rollback()
            raise HTTPException(status_code=409, detail="User could not be deleted") from exc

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
                status_code=409,
                detail="A record with these values already exists or violates a database constraint",
            ) from exc
