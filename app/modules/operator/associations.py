from sqlalchemy import Table, Column, String, ForeignKey
from app.shared import BaseModel

operator_emails = Table(
    "operator_emails",
    BaseModel.metadata,
    Column(
        "email_id",
        String(26),
        ForeignKey("Email.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    ),
    Column(
        "operator_id",
        String(26),
        ForeignKey("Operator.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    ),
)

operator_hotels = Table(
    "operator_hotel",
    BaseModel.metadata,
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

operator_phones = Table(
    "operator_phones",
    BaseModel.metadata,
    Column(
        "phone_id",
        String(26),
        ForeignKey("Phone.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    ),
    Column(
        "operator_id",
        String(26),
        ForeignKey("Operator.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    ),
)
