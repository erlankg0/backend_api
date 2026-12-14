from app.modules.hotel import Hotel
from app.modules.market.model import Market
from app.shared import Base, TimestampMixin, Currency
from sqlalchemy import String, ForeignKey, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .enum import ContractStatus, BoardType
from datetime import datetime


class Contract(Base, TimestampMixin):
    __tablename__ = "Contract"

    title: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False,
    )

    hotel_id: Mapped[str] = relationship(
        ForeignKey("Hotel.id", ondelete="CASCADE"),
        nullable=False,
    )

    hotel: Mapped["Hotel"] = relationship(
        back_populates="contracts",
    )

    status: Mapped[ContractStatus] = mapped_column(
        default=ContractStatus.PENDING,
        nullable=False,
    )

    board_type: Mapped[BoardType] = mapped_column(
        default=BoardType.UAI,
        nullable=False,
    )

    currency: Mapped[Currency] = mapped_column(
        default=Currency.EUR,
        nullable=False,
    )

    sales_start_date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    sales_end_date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    check_in_date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )

    check_out_date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )

    markets: Mapped[list["Market"]] = relationship(
        back_populates="contract",
    )
