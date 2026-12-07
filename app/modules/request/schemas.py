from pydantic import Field, BaseModel, ConfigDict
from .enum import RequestKey


class RequestCreate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="ignore",
        populate_by_name=True,
    )

    title: str = Field(
        description='Названия',
        examples=['Деская кровать', 'плед']
    )

    icon: RequestKey = Field(
        description='Иконка',
        examples=[RequestKey.BABY_COT]
    )


class RequestRoomResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    title: str


class RequestResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    title: str
    icon: RequestKey
    rooms: list[RequestRoomResponse] = Field(default_factory=list)
