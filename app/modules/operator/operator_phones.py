from sqlalchemy import Table, Column, String, ForeignKey
from app.shared import Base

operator_phones = Table(
    "operator_phones",
    Base.metadata,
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
