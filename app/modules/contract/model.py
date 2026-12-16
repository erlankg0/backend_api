from datetime import date

from sqlalchemy import String, ForeignKey, Enum, Date, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.shared import BaseModel, TimestampMixin, Currency
from .associations import contract_market, contract_room
from .enum import ContractStatus, BoardType


class Contract(BaseModel, TimestampMixin):
    __tablename__ = "Contract"

    __table_args__ = (
        Index("ix_contract_hotel_id", "hotel_id"),
        Index("ix_contract_agency_id", "agency_id"),
        Index("ix_contract_status", "status"),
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

    title: Mapped[str] = mapped_column(String, unique=True, nullable=False)

    hotel_id: Mapped[str] = mapped_column(
        ForeignKey("Hotel.id", ondelete="RESTRICT"), nullable=False
    )

    hotel: Mapped["Hotel"] = relationship(back_populates="contracts")

    agency_id: Mapped[str] = mapped_column(
        ForeignKey("Agency.id", ondelete="RESTRICT"), nullable=False
    )

    agency: Mapped["Agency"] = relationship(back_populates="contracts")

    status: Mapped[ContractStatus] = mapped_column(
        Enum(ContractStatus),
        default=ContractStatus.DRAFT,
        nullable=False,
    )

    board_type: Mapped[BoardType] = mapped_column(
        Enum(BoardType), default=BoardType.AI, nullable=False
    )

    currency: Mapped[Currency] = mapped_column(Enum(Currency), default=Currency.EUR, nullable=False)

    sales_start: Mapped[date] = mapped_column(Date, nullable=False)

    sales_end: Mapped[date] = mapped_column(Date, nullable=False)

    check_in: Mapped[date] = mapped_column(Date, nullable=False)

    check_out: Mapped[date] = mapped_column(Date, nullable=False)

    markets: Mapped[list["Market"]] = relationship(
        secondary=contract_market,
        back_populates="contracts",
    )

    contract_rooms: Mapped[list["ContractRoom"]] = relationship(
        secondary=contract_room,
        back_populates="contracts",
    )

    periods: Mapped[list["ContractPeriod"]] = relationship(
        back_populates="contract"
    )
