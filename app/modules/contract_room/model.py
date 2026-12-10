from app.shared import Base, TimestampMixin
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey, UniqueConstraint, Index


class ContractRoom(Base, TimestampMixin):

    __tablename__ = "ContractRoom"

    __table_args__ = (
        UniqueConstraint(
            "room_id",
            "code",
            name="uq_contract_room_contract_code"
        ),
        UniqueConstraint(
            "room_id",
            "title",
            name="uq_contract_room_contact_title"
        ),
        Index("ix_contract_room_room_id", "room_id"),
    )

    title: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False
    )
    code: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False
    )

    room_id: Mapped[str] = mapped_column(
        ForeignKey("Room.id", ondelete="RESTRICT"),
        nullable=False,
    )

    room: Mapped["Room"] = relationship(
        back_populates="contract_rooms",
    )
