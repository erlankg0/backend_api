from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.modules.contract import contract_market
from app.shared import BaseModel


class Market(BaseModel):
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

    contracts: Mapped[list["Contract"]] = relationship(
        secondary=contract_market,
        back_populates="markets",
    )
