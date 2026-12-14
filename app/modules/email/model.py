from .enum import EmailCategory

from sqlalchemy import Enum, String, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.modules.operator import operator_emails
from app.shared import BaseModel, TimestampMixin


class Email(BaseModel, TimestampMixin):
    __tablename__ = "Email"

    title: Mapped[str] = mapped_column(
        String,
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False
    )

    category: Mapped[EmailCategory] = mapped_column(
        Enum(EmailCategory),
        default=EmailCategory.GENERAL,
        nullable=False
    )

    is_primary: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )

    operators: Mapped[list["Operator"]] = relationship(
        secondary=operator_emails,
        back_populates="emails",
    )

