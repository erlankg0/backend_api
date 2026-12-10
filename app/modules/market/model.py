from app.shared import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String


class Market(Base):
    __tablename__ = "Market"

    title: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False,
    )

    code: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False,
    )

    countries: Mapped[list["Country"]] = relationship(
        back_populates="market",
    )