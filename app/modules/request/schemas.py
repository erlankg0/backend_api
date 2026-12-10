from pydantic import Field, BaseModel, ConfigDict
from .enum import RequestKey


class RequestCreate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
        validate_by_name=True,
        validate_by_alias=True,
    )


    title: str = Field(
        description='Названия',
        examples=['Деская кровать', 'плед']
    )

    icon: RequestKey = Field(
        description='Иконка',
        examples=[RequestKey.BABY_COT]
    )


class RequestResponse(BaseModel):

    id: str
    title: str
    icon: RequestKey
    rooms: list[str]
