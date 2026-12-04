from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.modules.users.model import Role
from typing import Optional


class UserBase(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="ignore",
        populate_by_name=True,
    )

    username: str = Field(
        min_length=6,
        max_length=50,
        description="Логин должен содержать минимум 6 символов",
    )

    first_name: Optional[str] = Field(default=None, alias="firstName")
    last_name: Optional[str] = Field(default=None, alias="lastName")
    avatar: Optional[str] = None


class UserLogin(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    email: EmailStr = Field(
        description="Email пользователя",
        examples=["user@gmail.com"],
    )
    password: str = Field(min_length=6)


class UserRegister(UserBase):
    email: EmailStr = Field(
        description="Email пользователя",
        examples=["user@gmail.com"],
    )
    password: str = Field(min_length=8, max_length=128)


class UserCreate(UserBase):
    email: EmailStr = Field(
        description="Email пользователя",
        examples=["user@gmail.com"],
    )
    password: str = Field(min_length=8, max_length=128)


class UserUpdate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        populate_by_name=True,
    )

    email: Optional[EmailStr] = Field(
        description="Email пользователя",
        examples=["user@gmail.com"],
    )

    first_name: Optional[str] = Field(default=None, alias="firstName")
    last_name: Optional[str] = Field(default=None, alias="lastName")
    username: Optional[str] = Field(default=None, min_length=6, max_length=50)
    avatar: Optional[str] = None


class UserResponse(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True,
    )

    id: str
    email: Optional[EmailStr] = None
    username: Optional[str] = None
    first_name: Optional[str] = Field(default=None, alias="firstName")
    last_name: Optional[str] = Field(default=None, alias="lastName")
    avatar: Optional[str] = None
    provider: str
    role: Role
    created_at: datetime = Field(alias="createdAt")
