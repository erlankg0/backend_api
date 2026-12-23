from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict

from app.shared import ULIDStr
from ..room.schemas import RoomResponse


class ContractRoomCreate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
        validate_by_name=True,
        validate_by_alias=True,
    )

    title: str = Field(
        description="Названия Категории", examples=["Hotel Standard Room", "Junior Suite", "ECO"]
    )
    code: str = Field(description="Короткое названия", examples=["ECO", "STD", "DELUX", "SUITE"])

    room_id: ULIDStr


class ContractRoomResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    title: str
    code: str
    room_id: str
    room: RoomResponse
    created_at: datetime
    updated_at: datetime
