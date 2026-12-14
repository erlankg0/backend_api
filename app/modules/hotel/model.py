from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String

from app.modules.contract.model import Contract
from app.modules.operator import operator_hotels, Operator
from app.modules.room import Room

from app.shared import Base, TimestampMixin


class Hotel(Base, TimestampMixin):
    __tablename__ = "Hotel"

    title: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False
    )

    description: Mapped[str] = mapped_column(
        String,
        nullable=False,
        unique=False,
    )

    rooms: Mapped[list["Room"]] = relationship(
        back_populates="hotel",
        cascade="all, delete-orphan",
    )

    operators: Mapped[list["Operator"]] = relationship(
        secondary=operator_hotels,
        back_populates="hotels",
    )

    contracts: Mapped[list["Contract"]] = relationship(
        back_populates="hotel",
    )
