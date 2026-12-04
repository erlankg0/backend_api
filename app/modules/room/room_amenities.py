from sqlalchemy import Table, Column, String, ForeignKey
from app.shared import Base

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
