from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.modules.users.model import Role


class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    firstName: str | None = None
    lastName: str | None = None
    username: str | None = Field(default=None, min_length=3, max_length=50)


class UserUpdate(BaseModel):
    email: EmailStr | None = None
    firstName: str | None = None
    lastName: str | None = None
    username: str | None = Field(default=None, min_length=3, max_length=50)
    avatar: str | None = None


class UserResponse(BaseModel):
    id: str
    email: EmailStr | None
    firstName: str | None
    lastName: str | None
    username: str | None
    avatar: str | None
    provider: str
    role: Role
    createdAt: datetime

    model_config = ConfigDict(from_attributes=True)
