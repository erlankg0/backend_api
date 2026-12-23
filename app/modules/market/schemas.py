from pydantic import BaseModel, ConfigDict, Field
from app.shared import ULIDStr
from ..country import CountryResponse


class MarketCreate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
    )

    title: str = Field(
        description="The title of the market.",
        min_length=3,
        max_length=100,
        examples=["CIS", "Balkan"],
    )

    code: str = Field(
        description="The code of the market.",
        min_length=3,
        max_length=10,
    )

    country_ids: list[ULIDStr] = Field(
        default_factory=list,
        description="List of country IDs belonging to the market.",
    )


class MarketUpdate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
    )

    title: str | None = Field(
        default=None,
        min_length=3,
        max_length=100,
        description="The title of the market.",
    )

    code: str | None = Field(
        default=None,
        min_length=3,
        max_length=10,
        description="The code of the market.",
    )

    country_ids: list[ULIDStr] | None = Field(
        default=None,
        description="List of country IDs belonging to the market.",
    )


class MarketResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: ULIDStr
    title: str | None
    code: str | None
    countries: list[CountryResponse]
