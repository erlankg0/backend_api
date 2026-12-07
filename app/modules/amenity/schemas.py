from pydantic import BaseModel, Field, ConfigDict
from .enum import AmenityKey


class AmenityCreate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="ignore",
        populate_by_name=True,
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
    model_config = ConfigDict(
        str_strip_whitespace=True,
        from_attributes=True,
    )

    id: str
    title: str
    icon: str
    rooms: list[str]
