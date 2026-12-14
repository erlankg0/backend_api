from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.modules.agency.model import Agency
from app.shared import BaseModel, TimestampMixin
from .associations import operator_hotels, operator_phones, operator_emails

class Operator(BaseModel, TimestampMixin):
    __tablename__ = "Operator"

    title: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False,
    )

    hotels: Mapped[list["Hotel"]] = relationship(
        secondary=operator_hotels,
        back_populates="operators",
    )

    emails: Mapped[list["Email"]] = relationship(
        secondary=operator_emails,
        back_populates='operators'
    )

    phones: Mapped[list["Phone"]] = relationship(
        secondary=operator_phones,
        back_populates='operators'
    )

    agencies: Mapped[list["Agency"]] = relationship(Agency, back_populates="operator")
