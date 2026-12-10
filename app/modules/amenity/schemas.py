from pydantic import BaseModel, Field, ConfigDict
from .enum import AmenityKey


class AmenityCreate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
        validate_by_name=True,
        validate_by_alias=True,
    )

    icon: str = Field(
        description="Icon Enum",
        examples=[AmenityKey.BALCONY],
    )

    title: str = Field(
        min_length=3,
        description="Названия",
        examples=['Wi-Fi', 'Balcony'],
    )


class AmenityResponse(BaseModel):
    id: str
    title: str
    icon: str
    rooms: list[str]
