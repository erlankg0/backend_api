from app.modules.contract.model import Contract
from app.modules.country.model import Country
from app.shared import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey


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

    contract_id: Mapped[str] = mapped_column(
        ForeignKey("Contract.id", ondelete="CASCADE"),
    )

    contract: Mapped["Contract"] = relationship(
        back_populates="markets",
    )
