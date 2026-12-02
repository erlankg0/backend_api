import enum
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, Enum, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.shared import Base, generate_ulid


if TYPE_CHECKING:
    from app.modules.token.model import Token


class Role(str, enum.Enum):
    ADMIN = "ADMIN"
    USER = "USER"


class User(Base):
    __tablename__ = "User"

    id: Mapped[str] = mapped_column(String(26), primary_key=True, default=generate_ulid)

    email: Mapped[str | None] = mapped_column(String, unique=True, nullable=True)

    passwordHash: Mapped[str | None] = mapped_column(String, nullable=True)

    firstName: Mapped[str | None] = mapped_column(String, nullable=True)

    lastName: Mapped[str | None] = mapped_column(String, nullable=True)

    provider: Mapped[str] = mapped_column(String, default="local", nullable=False)

    role: Mapped[Role] = mapped_column(Enum(Role, name="Role"), default=Role.USER, nullable=False)

    avatar: Mapped[str | None] = mapped_column(String, nullable=True)

    username: Mapped[str | None] = mapped_column(String, unique=True, nullable=True)

    googleId: Mapped[str | None] = mapped_column(String, unique=True, nullable=True)

    createdAt: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    updatedAt: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False
    )

    tokens: Mapped[list["Token"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )
