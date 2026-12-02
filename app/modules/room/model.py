import enum
from typing import Optional

from sqlalchemy import (
    and_,
    CheckConstraint,
    Column,
    Enum,
    event,
    ForeignKey,
    Index,
    Integer,
    String,
    Table,
)
from sqlalchemy.orm import Mapped, foreign, mapped_column, relationship

from app.modules.file import FileRelation
from app.shared import Base, generate_ulid


class Category(str, enum.Enum):
    ROOM = "ROOM"
    SUIT = "SUIT"
    VILLA = "VILLA"


room_amenities = Table(
    "room_amenities",
    Base.metadata,
    Column(
        "room_id",
        String(26),
        ForeignKey("Room.id", ondelete="CASCADE"),
        primary_key=True,
    ),
    Column(
        "amenity_id",
        String(26),
        ForeignKey("Amenity.id", ondelete="CASCADE"),
        primary_key=True,
    ),
)

room_requests = Table(
    "room_requests",
    Base.metadata,
    Column(
        "room_id",
        String(26),
        ForeignKey("Room.id", ondelete="CASCADE"),
        primary_key=True,
    ),
    Column(
        "request_id",
        String(26),
        ForeignKey("Request.id", ondelete="CASCADE"),
        primary_key=True,
    ),
)


class Room(Base):
    __tablename__ = "Room"
    __table_args__ = (
        CheckConstraint("max_adults >= 1", name="ck_room_max_adults_min"),
        Index("ix_room_hotel_id", "hotel_id"),
    )

    id: Mapped[str] = mapped_column(
        String(26),
        primary_key=True,
        default=generate_ulid,
    )
    title: Mapped[str] = mapped_column(
        String,
        unique=False,
        nullable=False,
    )
    description: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    category: Mapped[Category] = mapped_column(
        Enum(Category, name="category"),
        default=Category.ROOM,
        nullable=False,
    )

    hotel_id: Mapped[str] = mapped_column(
        String(26),
        ForeignKey("Hotel.id", ondelete="CASCADE"),
        nullable=False,
    )

    hotel: Mapped["Hotel"] = relationship(back_populates="rooms")

    max_adults: Mapped[int] = mapped_column(
        Integer,
        default=2,
        nullable=False,
    )
    max_children: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )
    max_babies: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )
    max_occupancy: Mapped[int] = mapped_column(
        Integer,
        default=3,
        nullable=False,
    )
    bedroom_count: Mapped[int] = mapped_column(
        Integer,
        default=1,
        nullable=False,
    )

    amenities: Mapped[list["Amenity"]] = relationship(
        secondary=room_amenities,
        back_populates="rooms",
    )

    requests: Mapped[list["Request"]] = relationship(
        secondary=room_requests, back_populates="rooms"
    )

    file_relations: Mapped[list["FileRelation"]] = relationship(
        "FileRelation",
        primaryjoin=lambda: and_(
            Room.id == foreign(FileRelation.entity_id),
            FileRelation.entity_type == "Room",
        ),
        back_populates="room",
        cascade="all, delete-orphan",
    )


@event.listens_for(Room.file_relations, "append")
def _set_room_file_relation_type(room: Room, relation: FileRelation, initiator) -> None:
    relation.entity_type = "Room"
