from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.shared import Base, generate_ulid


if TYPE_CHECKING:
    from app.modules.users.model import User


class Token(Base):
    __tablename__ = "Token"

    id: Mapped[str] = mapped_column(String(26), primary_key=True, default=generate_ulid)

    refreshToken: Mapped[str] = mapped_column(String, unique=True, nullable=False)

    expriresAt: Mapped[datetime] = mapped_column(
        "expriresAt", DateTime(timezone=True), nullable=False
    )

    userId: Mapped[str] = mapped_column(ForeignKey("User.id", ondelete="CASCADE"), nullable=False)

    user: Mapped["User"] = relationship(back_populates="tokens")
