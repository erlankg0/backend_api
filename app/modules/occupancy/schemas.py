
from pydantic import BaseModel, Field, ConfigDict

from app.shared import ULIDStr


class OccupancyCreate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )

    title: str = Field(
        min_length=3,
        description="Название",
        examples=["DBL 2 Adults 1 CHD"]
    )

    adults: int = Field(
        default=2,
        ge=1,
        description="Количество взрослых"
    )

    children: int = Field(
        default=0,
        ge=0,
        description="Количество детей"
    )

    babies: int = Field(
        default=0,
        ge=0,
        description="Количество малышей"
    )


class OccupancyResponse(BaseModel):
    id: ULIDStr
    title: str
    adults: int
    children: int
    babies: int
