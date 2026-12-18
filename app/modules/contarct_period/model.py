from datetime import date

from sqlalchemy import String, ForeignKey, Date
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.shared import BaseModel, TimestampMixin


class ContractPeriod(BaseModel, TimestampMixin):
    __tablename__ = "ContractPeriod"

    title: Mapped[str] = mapped_column(
        String,
        nullable=False
    )

    contract_id: Mapped[str] = mapped_column(
        ForeignKey("Contract.id", ondelete="RESTRICT"),
        nullable=False
    )

    contract: Mapped["Contract"] = relationship(
        back_populates="periods"
    )

    prices: Mapped[list["ContractPrice"]] = relationship(
        back_populates="period"
    )

    start_date: Mapped[date] = mapped_column(Date, nullable=False)

    end_date: Mapped[date] = mapped_column(Date, nullable=False)
