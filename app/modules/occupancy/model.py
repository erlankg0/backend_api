from sqlalchemy import String, Integer, CheckConstraint, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.shared import BaseModel, TimestampMixin


class Occupancy(BaseModel, TimestampMixin):
    __tablename__ = "Occupancy"

    title: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    adults: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    children: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    babies: Mapped[int] = mapped_column(Integer, default=0, nullable=False)

    rule_items: Mapped[list["OccupancyRuleItem"]] = relationship(
        back_populates="occupancy",
    )
    prices: Mapped[list["ContractPrice"]] = relationship(back_populates="occupancy")

    __table_args__ = (
        CheckConstraint("adults >= 1", name="check_occupancy_adults"),
        CheckConstraint("children >= 0", name="check_occupancy_children"),
        CheckConstraint("babies >= 0", name="check_occupancy_babies"),
        UniqueConstraint("adults", "children", "babies", name="uq_occupancy_composition"),
    )
