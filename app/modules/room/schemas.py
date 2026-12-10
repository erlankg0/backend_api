from pydantic import BaseModel, ConfigDict, Field

from app.modules.amenity.enum import AmenityKey
from app.modules.request.enum import RequestKey
from app.shared import ULIDStr
from .enum import Category


class RoomFileCreate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
        validate_by_name=True,
        validate_by_alias=True,
    )

    file_id: str = Field(
        min_length=26,
        max_length=26,
        description="ID ранее загруженного файла",
    )
    purpose: str = Field(
        min_length=1,
        description="Назначение файла, например cover или gallery",
    )
    position: int = Field(
        default=0,
        ge=0,
        description="Порядок отображения файла",
    )


class RoomCreate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
    )

    title: str = Field(
        min_length=5,
        max_length=50,
        description="Название номера",
        examples=["Hotel Standard Room", "Villa Standard Room"],
    )

    description: str | None = Field(
        default=None,
        description="Описание номера",
    )

    category: Category = Field(
        description="Категория номера",
        examples=[Category.ROOM],
    )

    hotel_id: ULIDStr

    max_adults: int = Field(
        ge=1,
        description="Максимальное количество взрослых",
    )

    max_children: int = Field(
        default=0,
        ge=0,
        description="Максимальное количество детей",
    )

    max_babies: int = Field(
        default=0,
        ge=0,
        description="Максимальное количество малышей",
    )

    max_occupancy: int = Field(
        ge=1,
        description="Максимальное количество гостей",
    )

    bedroom_count: int = Field(
        ge=0,
        description="Количество спален",
    )

    amenity_ids: list[str] = Field(
        default_factory=list,
        description="ID удобств для номера",
    )

    request_ids: list[str] = Field(
        default_factory=list,
        description="ID доступных запросов для номера",
    )

    files: list[RoomFileCreate] = Field(
        default_factory=list,
        description="Файлы комнаты с назначением и порядком отображения",
    )


class RoomAmenityResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    title: str
    icon: AmenityKey


class RoomRequestResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    title: str
    icon: RequestKey


class RoomFileAssetResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    public_id: str
    url: str
    format: str | None
    type: str


class RoomFileResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    file_id: str
    purpose: str
    position: int
    file: RoomFileAssetResponse


class RoomResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    title: str
    description: str | None
    category: Category
    hotel_id: str
    max_adults: int
    max_children: int
    max_babies: int
    max_occupancy: int
    bedroom_count: int
    amenities: list[RoomAmenityResponse] = Field(default_factory=list)
    requests: list[RoomRequestResponse] = Field(default_factory=list)
    files: list[RoomFileResponse] = Field(default_factory=list, validation_alias="file_relations")
