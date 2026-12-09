from pydantic import BaseModel, ConfigDict, Field
from .enum import PhoneCategory


class PhoneCreate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="ignore",
        populate_by_name=True,
    )

    title: str = Field(
        title="Title",
        description="The title of the hotel.",
        examples=['Sales Management, Murat'],
        min_length=3,
        max_length=50,
    )

    category: PhoneCategory = Field(
        title="Category",
        description="The category of the hotel.",
        examples=[PhoneCategory.GENERAL],
    )

    phone: str = Field(
        pattern=r"^\+[1-9]\d{7,14}$",
        description="Телефон в международном формате E.164",
        examples=["+905321234567"],
    )

    is_primary: bool = Field(
        default=False,
        description='Отметка главного телефона',
        examples=[True],
    )


class PhoneResponse(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="ignore",
        populate_by_name=True,
    )
    id: str
    title: str
    category: PhoneCategory
    phone: str
    is_primary: bool
    is_active: bool
