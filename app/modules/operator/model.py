from sqlalchemy import String, Table, Column, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.shared import Base, generate_ulid


operator_hotels = Table(
    "operator_hotel",
    Base.metadata,
    Column(
        "hotel_id",
        String(26),
        ForeignKey("Hotel.id", ondelete="CASCADE"),
        primary_key=True,
    ),
    Column(
        "operator_id",
        String(26),
        ForeignKey("Operator.id", ondelete="CASCADE"),
        primary_key=True,
    ),
)


class Operator(Base):
    __tablename__ = "Operator"

    id: Mapped[str] = mapped_column(
        String(26),
        primary_key=True,
        default=generate_ulid,
    )

    title: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False,
    )

    hotels: Mapped[list["Hotel"]] = relationship(
        secondary=operator_hotels,
        back_populates="operators",
    )