from sqlalchemy import String, Boolean, Integer
from sqlalchemy.orm import Mapped, mapped_column

from app.shared import BaseModel, TimestampMixin


class ContractRate(BaseModel, TimestampMixin):
    __tablename__ = "ContractRate"

    title: Mapped[str] = mapped_column(
        String,
        nullable=False
    )
    code: Mapped[str] = mapped_column(
        String,
        nullable=False
    )

    is_refundable: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True
    )

    priority: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0
    )
