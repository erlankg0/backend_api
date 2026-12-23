from sqlalchemy import String, ForeignKey, UniqueConstraint, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.modules.contract import contract_room
from app.shared import BaseModel, TimestampMixin


class ContractRoom(BaseModel, TimestampMixin):
    __tablename__ = "ContractRoom"

    __table_args__ = (
        UniqueConstraint("room_id", "code", name="uq_contract_room_contract_code"),
        UniqueConstraint("room_id", "title", name="uq_contract_room_contact_title"),
        Index("ix_contract_room_room_id", "room_id"),
    )

    title: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    code: Mapped[str] = mapped_column(String, unique=True, nullable=False)

    room_id: Mapped[str] = mapped_column(
        ForeignKey("Room.id", ondelete="RESTRICT"),
        nullable=False,
    )

    room: Mapped["Room"] = relationship(
        back_populates="contract_rooms",
    )

    contracts: Mapped[list["Contract"]] = relationship(
        secondary=contract_room,
        back_populates="contract_rooms",
    )

    prices: Mapped[list["ContractPrice"]] = relationship(
        back_populates="contract_room"
    )
    occupancy_rules: Mapped[list["OccupancyRule"]] = relationship(
        back_populates="contract_room",
    )
