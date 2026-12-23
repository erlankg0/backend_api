from argon2 import PasswordHasher
from argon2.exceptions import VerificationError, VerifyMismatchError
from fastapi import HTTPException
from sqlalchemy import delete
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from .repository import UserRepository
from .schemas import AuthTokenResponse, UserCreate, UserResponse, UserUpdate
from .security import create_access_token
from app.modules.token.model import Token

password_hasher = PasswordHasher()
dummy_password_hash = password_hasher.hash("invalid-login-timing-protection")


class UserService:
    users: UserRepository
    session: AsyncSession

    def __init__(self, session: AsyncSession) -> None:
        self.users = UserRepository(session=session)
        self.session = session

    async def create(self, data: UserCreate):
        email = str(data.email).lower()
        if await self.users.get_by_email(email):
            raise HTTPException(status_code=409, detail="Email is already registered")
        if data.username and await self.users.get_by_username(data.username):
            raise HTTPException(status_code=409, detail="Username is already taken")
        values = data.model_dump(exclude={"password"})
        values["email"] = email
        values["passwordHash"] = password_hasher.hash(data.password)
        return await self._save(lambda: self.users.create(**values))

    async def login(self, *, email: str, password: str) -> AuthTokenResponse:
        user = await self.users.get_by_email(email.lower())
        stored_hash = user.passwordHash if user and user.passwordHash else dummy_password_hash
        password_valid = False
        try:
            password_valid = password_hasher.verify(stored_hash, password)
        except (VerifyMismatchError, VerificationError):
            pass

        if user is None or user.passwordHash is None or not password_valid:
            raise HTTPException(
                status_code=401,
                detail="Invalid email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )

        token, expires_in = create_access_token(
            user_id=user.id,
            token_version=user.token_version,
        )
        return AuthTokenResponse(
            access_token=token,
            expires_in=expires_in,
            user=UserResponse.model_validate(user),
        )

    async def logout_all(self, *, user_id: str) -> None:
        user = await self.users.get_by_id(user_id)
        if user is None:
            raise HTTPException(status_code=401, detail="User no longer exists")
        user.token_version += 1
        await self.session.execute(delete(Token).where(Token.userId == user_id))
        await self.session.commit()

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
