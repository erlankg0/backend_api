from sqlalchemy import Table, Column, String, ForeignKey
from app.shared import BaseModel

room_amenities = Table(
    "room_amenities",
    BaseModel.metadata,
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
    BaseModel.metadata,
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
