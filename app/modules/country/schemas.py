from pydantic import BaseModel, Field, ConfigDict
from app.shared import ULIDStr


class CountryCreate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
        validate_by_name=True,
        validate_by_alias=True,
    )

    title: str = Field(
        description="The title of the country.",
        examples=["Turkey", "USA"],
        min_length=3,
        max_length=100,
    )

    code: str = Field(
        description="The code of the country.",
        examples=["TW", "USA", "TC"],
        min_length=3,
        max_length=10,
    )

    market_id: ULIDStr | None


class CountryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: ULIDStr
    title: str
    code: str
    market_id: ULIDStr | None
