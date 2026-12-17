from datetime import date
from decimal import Decimal

from sqlalchemy import (
    Numeric,
    Enum,
    ForeignKey,
    Date,
    UniqueConstraint,
    Index,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.shared import BaseModel, TimestampMixin
from .enum import PriceSource


class ContractPrice(BaseModel, TimestampMixin):
    __tablename__ = "ContractPrice"

    contract_room_id: Mapped[str] = mapped_column(
        ForeignKey("ContractRoom.id", ondelete="RESTRICT"),
        nullable=False,
    )

    contract_room: Mapped["ContractRoom"] = relationship(
        back_populates="prices",
    )

    contract_rate_id: Mapped[str] = mapped_column(
        ForeignKey("ContractRate.id", ondelete="RESTRICT"),
        nullable=False,
    )

    contract_rate: Mapped["ContractRate"] = relationship(
        back_populates="prices",
    )

    occupancy_id: Mapped[str] = mapped_column(
        ForeignKey("Occupancy.id", ondelete="RESTRICT"),
        nullable=False,
    )

    occupancy: Mapped["Occupancy"] = relationship(
        back_populates="prices",
    )

    period_id: Mapped[str | None] = mapped_column(
        ForeignKey("ContractPeriod.id", ondelete="SET NULL"),
        nullable=True,
    )

    period: Mapped["ContractPeriod | None"] = relationship(
        back_populates="prices",
    )

    date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
    )

    source: Mapped[PriceSource] = mapped_column(
        Enum(PriceSource),
        default=PriceSource.DERIVED,
        nullable=False,
    )

    __table_args__ = (
        UniqueConstraint(
            "contract_room_id",
            "contract_rate_id",
            "occupancy_id",
            "date",
            name="uq_contract_price_room_rate_occupancy_date",
        ),

        Index("ix_contract_price_room_date", "contract_room_id", "date"),
        Index("ix_contract_price_room_rate_date", "contract_room_id", "contract_rate_id", "date"),
        Index("ix_contract_price_room_occupancy_date", "contract_room_id", "occupancy_id", "date"),
        Index("ix_contract_price_room_source_date", "contract_room_id", "source", "date"),
        Index("ix_contract_price_period", "period_id"),
        Index("ix_contract_price_date", "date"),
    )
