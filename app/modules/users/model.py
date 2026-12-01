import enum
from ulid import ULID
from typing import Optional

from sqlalchemy import String, Enum, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from app.shared.database.base import Base


class Role(str, enum.Enum):
    ADMIN = "ADMIN"
    USER = "USER"


def generate_ulid():
    return str(ULID())


class User(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(
        String(26),
        primary_key=True,
        default=generate_ulid
    )

    email: Mapped[Optional[str]] = mapped_column(
        String,
        unique=True,
        nullable=True
    )

    passwordHash: Mapped[Optional[str]] = mapped_column(
        String,
        nullable=True
    )

    firstName: Mapped[Optional[str]] = mapped_column(
        String,
        nullable=True
    )

    lastName: Mapped[Optional[str]] = mapped_column(
        String,
        nullable=True
    )

    provider: Mapped[str] = mapped_column(
        String,
        default="local",
        nullable=False
    )

    role: Mapped[Role] = mapped_column(
        Enum(Role, name="Role"),
        default=Role.USER,
        nullable=False
    )

    avatar: Mapped[Optional[str]] = mapped_column(
        String,
        nullable=True
    )

    username: Mapped[Optional[str]] = mapped_column(
        String,
        unique=True,
        nullable=True
    )

    googleId: Mapped[Optional[str]] = mapped_column(
        String,
        unique=True,
        nullable=True
    )

    telegramId: Mapped[Optional[str]] = mapped_column(
        String,
        unique=True,
        nullable=True
    )

    createdAt: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updatedAt: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    tokens: Mapped[list["Token"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan"
    )


from app.modules.token.model import Token
