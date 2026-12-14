from sqlalchemy import Enum, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.shared import BaseModel
from app.modules.room import Room

from .enum import AmenityKey


class Amenity(BaseModel):
    __tablename__ = "Amenity"


    icon: Mapped[AmenityKey] = mapped_column(
        Enum(AmenityKey, name="amenity_key"),
        nullable=False,
    )

    title: Mapped[str] = mapped_column(
        String(120),
        unique=True,
        nullable=False,
    )

    rooms: Mapped[list["Room"]] = relationship(
        secondary="room_amenities",
        back_populates="amenities",
    )
