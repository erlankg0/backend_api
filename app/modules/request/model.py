import enum

from sqlalchemy import Enum, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.modules.room.model import Room
from app.shared import Base, generate_ulid


class RequestKey(str, enum.Enum):
    TOWEL = "TOWEL"
    PILLOW = "PILLOW"
    WATER = "WATER"
    CLEANING = "CLEANING"
    BREAKFAST = "BREAKFAST"
    ROOM_SERVICE = "ROOM_SERVICE"
    EXTRA_BED = "EXTRA_BED"
    BABY_COT = "BABY_COT"
    TAXI = "TAXI"
    LATE_CHECKOUT = "LATE_CHECKOUT"


class Request(Base):
    __tablename__ = "Request"

    id: Mapped[str] = mapped_column(
        primary_key=True,
        default=generate_ulid,
        nullable=False,
    )

    title: Mapped[str] = mapped_column(String, unique=True, nullable=False)

    icon: Mapped[RequestKey] = mapped_column(
        Enum(RequestKey, name="amenity_key"),
        nullable=False,
    )

    rooms: Mapped[list["Room"]] = relationship(
        secondary="room_amenities",
        back_populates="amenities",
    )
