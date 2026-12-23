from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.modules.users.model import Role


class UserBase(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
        validate_by_name=True,
        validate_by_alias=True,
    )

    username: str = Field(
        min_length=6,
        max_length=50,
        description="Логин должен содержать минимум 6 символов",
    )

    firstName: str | None = Field(default=None, alias="firstName")
    lastName: str | None = Field(default=None, alias="lastName")
    avatar: str | None = None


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
        extra="forbid",
        validate_by_name=True,
        validate_by_alias=True,
    )

    email: EmailStr | None = Field(
        default=None,
        description="Email пользователя",
        examples=["user@gmail.com"],
    )

    firstName: str | None = Field(default=None, alias="firstName")
    lastName: str | None = Field(default=None, alias="lastName")
    username: str | None = Field(default=None, min_length=6, max_length=50)
    avatar: str | None = None


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True, validate_by_name=True, validate_by_alias=True)

    id: str
    email: EmailStr | None = None
    username: str | None = None
    first_name: str | None = Field(default=None, alias="firstName")
    last_name: str | None = Field(default=None, alias="lastName")
    avatar: str | None = None
    provider: str
    role: Role
    created_at: datetime = Field(alias="createdAt")


class AuthTokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    expires_in: int
    user: UserResponse


class AuthLoginResponse(BaseModel):
    csrf_token: str
    expires_in: int
    data: UserResponse


class UserEnvelope(BaseModel):
    data: UserResponse


class AuthRefreshResponse(BaseModel):
    message: str
    csrf_token: str
    expires_in: int
