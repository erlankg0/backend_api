from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.shared import BaseModel, TimestampMixin


class Token(BaseModel, TimestampMixin):
    __tablename__ = "Token"

    refreshToken: Mapped[str] = mapped_column(String, unique=True, nullable=False)

    expriresAt: Mapped[datetime] = mapped_column(
        "expriresAt", DateTime(timezone=True), nullable=False
    )

    userId: Mapped[str] = mapped_column(ForeignKey("User.id", ondelete="CASCADE"), nullable=False)

    user: Mapped["User"] = relationship(back_populates="tokens")
