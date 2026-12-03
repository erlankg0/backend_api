from app.shared.database import Base
from app.shared.lib import generate_ulid
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String
from app.modules.operator import operator_hotels

class Hotel(Base):
    __tablename__ = "Hotel"

    id: Mapped[str] = mapped_column(
        String(26),
        primary_key=True,
        default=generate_ulid
    )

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
