from pydantic import BaseModel, ConfigDict, Field


class HotelCreate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="ignore",
        populate_by_name=True,
    )

    title: str = Field(
        description="Title",
        examples=['Utopia World Hotel', 'Utopia Beach Club Hotel', 'Rubi Platinum Sing'],
        min_length=5,
        max_length=256,
    )

    description: str = Field(
        description="Description",
    )


class HotelResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    title: str
    description: str | None
    rooms: list[str] | None
    operators: list[str] | None
