from app.shared import ULIDStr
from pydantic import Field, BaseModel, ConfigDict
from ..hotel.schemas import HotelResponse
from ..email.schemas import EmailResponse


class OperatorCreate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
        validate_by_name=True,
        validate_by_alias=True,
    )

    title: str = Field(
        min_length=3,
        max_length=20,
        description="Названия оператора",
        examples=["Anex tour", "MTS", "Odeon Tour"],
    )

    hotel_id: ULIDStr

    email_ids: list[str] = Field(
        default_factory=list,
        description="Список ID электронных адресов",
    )

    phone_ids: list[str] = Field(
        default_factory=list,
        description="Список ID телефонов",
    )


class OperatorResponse(BaseModel):
    id: str
    title: str
    hotels: list[HotelResponse] = Field(default_factory=list)
    emails: list[EmailResponse] = Field(default_factory=list)
