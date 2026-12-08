from sqlalchemy import String, Table, Column, ForeignKey
from app.shared import Base

operator_hotels = Table(
    "operator_hotel",
    Base.metadata,
    Column(
        "hotel_id",
        String(26),
        ForeignKey("Hotel.id", ondelete="CASCADE"),
        primary_key=True,
    ),
    Column(
        "operator_id",
        String(26),
        ForeignKey("Operator.id", ondelete="CASCADE"),
        primary_key=True,
    ),
)
