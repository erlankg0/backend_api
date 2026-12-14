from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.modules.agency.model import Agency
from app.modules.email import Email
from app.modules.hotel import Hotel
from app.modules.phone import Phone
from app.shared import Base, TimestampMixin
from .operator_hotels import operator_hotels
from .operator_emails import operator_emails
from .operator_phones import operator_phones


class Operator(Base, TimestampMixin):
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
        secondary=operator_emails, back_populates="operators"
    )

    phones: Mapped[list["Phone"]] = relationship(
        secondary=operator_phones, back_populates="operators"
    )

    agencies: Mapped[list["Agency"]] = relationship(Agency, back_populates="operator")
