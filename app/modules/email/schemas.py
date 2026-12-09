from typing import Optional
from datetime import datetime
from pydantic import EmailStr, Field, BaseModel, ConfigDict
from .enum import EmailCategory

class EmailCreate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="ignore",
        populate_by_name=True,
    )

    email: EmailStr = Field(
        description="Email пользователя",
        examples=["user@gmail.com"],
    )

    title: str = Field(
        min_length=2,
        max_length=100,
        description="Кому принадлежит почта",
        examples=["Fun Sun info email"],
    )

    category: EmailCategory = Field(
        default=EmailCategory.GENERAL,
        description="Категория электронной почты",
        examples=[EmailCategory.GENERAL],
    )

    is_primary: Optional[bool] = Field(
        default=False,
        description="Является ли почта основной",
    )


class EmailUpdate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
        populate_by_name=True,
    )

    email: Optional[EmailStr]  = None

    title: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=100,
    )

    category: Optional[EmailCategory] = None

class EmailResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    title: str
    email: EmailStr
    category: EmailCategory
    is_primary: bool
    is_active: bool
    created_at: datetime
    updated_at: datetime

