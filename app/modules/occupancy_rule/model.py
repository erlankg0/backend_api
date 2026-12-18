from decimal import Decimal

from sqlalchemy import Numeric, ForeignKey, CheckConstraint, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.shared import BaseModel, TimestampMixin


class OccupancyRule(BaseModel, TimestampMixin):
    __tablename__ = "OccupancyRule"

    contract_room_id: Mapped[str] = mapped_column(
        ForeignKey("ContractRoom.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    multiplier: Mapped[Decimal] = mapped_column(Numeric(8, 4), nullable=False)

    contract_room: Mapped["ContractRoom"] = relationship(
        back_populates="occupancy_rules",
    )
    items: Mapped[list["OccupancyRuleItem"]] = relationship(
        back_populates="occupancy_rule",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )

    __table_args__ = (
        CheckConstraint("multiplier > 0", name="check_occupancy_rule_multiplier"),
        UniqueConstraint("id", "contract_room_id", name="uq_rule_id_room"),
    )