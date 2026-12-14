from datetime import datetime

from sqlalchemy import String, ForeignKey, Enum, DateTime, func, UniqueConstraint, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.shared import BaseModel, TimestampMixin, Currency
from .associations import contract_market, contract_room
from .enum import ContractStatus, BoardType


class Contract(BaseModel, TimestampMixin):
    __tablename__ = "Contract"

    __table_args__ = (
        UniqueConstraint(
            "hotel_id",
            "agency_id",
            "title",
            name="uq_contract_hotel_agency_title",
        ),
        Index(
            "ix_contract_hotel_status",
            "hotel_id",
            "status",
        ),
        Index(
            "ix_contract_agency_status",
            "agency_id",
            "status",
        ),
    )

    title: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False
    )

    hotel_id: Mapped[str] = mapped_column(
        ForeignKey('Hotel.id', ondelete="RESTRICT"),
        nullable=False
    )

    hotel: Mapped["Hotel"] = relationship(
        back_populates="contracts"
    )

    agency_id: Mapped[str] = mapped_column(
        ForeignKey('Agency.id', ondelete='RESTRICT'),
        nullable=False
    )

    agency: Mapped["Agency"] = relationship(
        back_populates="contracts"
    )

    status: Mapped[ContractStatus] = mapped_column(
        Enum(ContractStatus),
        default=ContractStatus.DRAFT,
        nullable=False,
    )

    board_type: Mapped[BoardType] = mapped_column(
        Enum(BoardType),
        default=BoardType.UAI,
        nullable=False
    )

    currency: Mapped[Currency] = mapped_column(
        Enum(Currency),
        default=Currency.EUR,
        nullable=False
    )

    sales_start: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    sales_end: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    markets: Mapped[list["Market"]] = relationship(
        secondary=contract_market,
        back_populates="contracts",
    )

    contract_rooms: Mapped[list["ContractRoom"]] = relationship(
        secondary=contract_room,
        back_populates="contracts",
    )
