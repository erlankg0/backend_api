from sqlalchemy import ForeignKey, UniqueConstraint, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.shared import BaseModel, TimestampMixin


class OccupancyRuleItem(BaseModel, TimestampMixin):
    __tablename__ = "OccupancyRuleItem"

    occupancy_rule_id: Mapped[str] = mapped_column(
        ForeignKey("OccupancyRule.id", ondelete="CASCADE"),
        nullable=False,
    )

    occupancy_id: Mapped[str] = mapped_column(
        ForeignKey("Occupancy.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )

    occupancy_rule: Mapped["OccupancyRule"] = relationship(
        back_populates="occupancies",
    )

    occupancy: Mapped["Occupancy"] = relationship(
        back_populates="occupancy_rules",
    )

    __table_args__ = (
        UniqueConstraint(
            "occupancy_rule_id",
            "occupancy_id",
            name="uq_occupancy_rule_item",
        ),
    )