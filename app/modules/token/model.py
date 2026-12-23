from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.shared import BaseModel, TimestampMixin


if TYPE_CHECKING:
    from app.modules.users.model import User


class Token(BaseModel, TimestampMixin):
    __tablename__ = "Token"

    token_hash: Mapped[str] = mapped_column("refreshToken", String, unique=True, nullable=False)

    expires_at: Mapped[datetime] = mapped_column(
        "expriresAt", DateTime(timezone=True), nullable=False
    )

    user_id: Mapped[str] = mapped_column(
        "userId", ForeignKey("User.id", ondelete="CASCADE"), nullable=False
    )

    user: Mapped["User"] = relationship(back_populates="tokens")
