from pydantic import Field, BaseModel, ConfigDict
from ..hotel.schemas import HotelResponse
from ..email.schemas import EmailResponse


class OperatorCreate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="ignore",
        populate_by_name=True,
    )

    title: str = Field(
        min_length=3,
        max_length=20,
        description='Названия оператора',
        examples=["Anex tour", "MTS", "Odeon Tour"]
    )

    hotel_id: str = Field(
        min_length=26,
        max_length=26,
        description="ID Отеля"
    )

    email_ids: list[str] = Field(
        default_factory=list,
        description="Список ID электронных адресов",
    )

    phone_ids: list[str] = Field(
        default_factory=list,
        description="Список ID телефонов",
    )


class OperatorResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    title: str
    hotels: list[HotelResponse] = Field(default_factory=list)
    emails: list[EmailResponse] = Field(default_factory=list)
