from app.modules.market.model import Market
from app.shared import Base
from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship


class Country(Base):
    __tablename__ = "Country"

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

    market_id: Mapped[str] = mapped_column(
        ForeignKey("Market.id", ondelete="CASCADE"),
        nullable=False,
    )

    market: Mapped["Market"] = relationship(
        back_populates="countries",
    )
