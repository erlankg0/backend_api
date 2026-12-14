from sqlalchemy import Table, Column, String, ForeignKey
from app.shared import Base

operator_emails = Table(
    "operator_emails",
    Base.metadata,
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
