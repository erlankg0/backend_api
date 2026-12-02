from ulid import ULID

from datetime import datetime

from sqlalchemy import String, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.shared.database.base import Base


class Token(Base):
    __tablename__ = "Token"

    id: Mapped[str] = mapped_column(
        String(26),
        primary_key=True,
        default=lambda: str(ULID())
    )

    refreshToken: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False
    )

    expriresAt: Mapped[datetime] = mapped_column(
        "expriresAt",
        DateTime(timezone=True),
        nullable=False
    )

    userId: Mapped[str] = mapped_column(
        ForeignKey("User.id", ondelete="CASCADE"),
        nullable=False
    )

    user: Mapped["User"] = relationship(
        back_populates="tokens"
    )
