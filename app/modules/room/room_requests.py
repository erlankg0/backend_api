from sqlalchemy import Table, Column, String, ForeignKey
from app.shared import Base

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
