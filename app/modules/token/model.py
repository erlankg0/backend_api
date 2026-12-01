import ulid

from datetime import datetime

from sqlalchemy import String, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.shared.database.base import Base


class Token(Base):
    __tablename__ = "Token"

    id: Mapped[str] = mapped_column(
        String(26),
        primary_key=True,
        default=lambda: str(ulid.new())
    )

    refreshToken: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False
    )

    expiresAt: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False
    )

    userId: Mapped[str] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False
    )

    user: Mapped["User"] = relationship(
        back_populates="tokens"
    )