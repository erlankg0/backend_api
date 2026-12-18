from sqlalchemy import ForeignKey, ForeignKeyConstraint, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.shared import BaseModel, TimestampMixin


class OccupancyRuleItem(BaseModel, TimestampMixin):
    __tablename__ = "OccupancyRuleItem"

    occupancy_rule_id: Mapped[str] = mapped_column(nullable=False)
    contract_room_id: Mapped[str] = mapped_column(nullable=False)
    occupancy_id: Mapped[str] = mapped_column(
        ForeignKey("Occupancy.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )

    occupancy_rule: Mapped["OccupancyRule"] = relationship(back_populates="items")
    occupancy: Mapped["Occupancy"] = relationship(back_populates="rule_items")

    __table_args__ = (
        ForeignKeyConstraint(
            ["occupancy_rule_id", "contract_room_id"],
            ["OccupancyRule.id", "OccupancyRule.contract_room_id"],
            ondelete="CASCADE",
            name="fk_item_rule_room",
        ),
        UniqueConstraint("occupancy_rule_id", "occupancy_id", name="uq_occupancy_rule_item"),
        UniqueConstraint("contract_room_id", "occupancy_id", name="uq_room_occupancy"),
    )