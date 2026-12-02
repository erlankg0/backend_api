import enum

from sqlalchemy import Enum, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.modules.room.model import Room
from app.shared import Base, generate_ulid


class AmenityKey(str, enum.Enum):
    WIFI = "WIFI"
    TV = "TV"
    SAFE = "SAFE"
    BALCONY = "BALCONY"
    AIR_CONDITIONER = "AIR_CONDITIONER"
    MINI_BAR = "MINI_BAR"
    KETTLE = "KETTLE"
    COFFEE_MACHINE = "COFFEE_MACHINE"
    HAIR_DRYER = "HAIR_DRYER"
    IRON = "IRON"
    IRON_BOARD = "IRON_BOARD"
    BATHROBE = "BATHROBE"
    SLIPPERS = "SLIPPERS"
    TOILETRIES = "TOILETRIES"
    TOWELS = "TOWELS"
    DESK = "DESK"
    SOFA = "SOFA"
    WARDROBE = "WARDROBE"
    TELEPHONE = "TELEPHONE"
    ROOM_SERVICE = "ROOM_SERVICE"
    DAILY_CLEANING = "DAILY_CLEANING"
    SEA_VIEW = "SEA_VIEW"
    GARDEN_VIEW = "GARDEN_VIEW"
    POOL_VIEW = "POOL_VIEW"
    MOUNTAIN_VIEW = "MOUNTAIN_VIEW"
    TERRACE = "TERRACE"
    PRIVATE_POOL = "PRIVATE_POOL"
    JACUZZI = "JACUZZI"
    HEATING = "HEATING"
    SOUNDPROOFING = "SOUNDPROOFING"


class Amenity(Base):
    __tablename__ = "Amenity"

    id: Mapped[str] = mapped_column(
        String(26),
        primary_key=True,
        default=generate_ulid,
    )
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
