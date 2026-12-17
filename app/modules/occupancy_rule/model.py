from decimal import Decimal

from sqlalchemy import Numeric, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.shared import BaseModel, TimestampMixin


class OccupancyRule(BaseModel, TimestampMixin):
    __tablename__ = "OccupancyRule"

    contract_room_id: Mapped[str | None] = mapped_column(
        ForeignKey("ContractRoom.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )

    contract_room: Mapped["ContractRoom | None" ] = relationship(
        back_populates="occupancy_rules",
    )
    multiplier: Mapped[Decimal] = mapped_column(
        Numeric(5, 4),
        nullable=False,
    )

    occupancies: Mapped[list["OccupancyRuleItem"]] = relationship(
        back_populates="occupancy_rule",
        cascade="all, delete-orphan",
    )
