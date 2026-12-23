import enum
from typing import Optional

from sqlalchemy import Enum, Integer, String, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.shared import BaseModel, TimestampMixin
from app.modules.token import Token


class Role(str, enum.Enum):
    ADMIN = "ADMIN"
    USER = "USER"


class User(BaseModel, TimestampMixin):
    __tablename__ = "User"

    email: Mapped[Optional[str]] = mapped_column(String, unique=True, nullable=True)

    passwordHash: Mapped[Optional[str]] = mapped_column(String, nullable=True)

    firstName: Mapped[Optional[str]] = mapped_column(String, nullable=True)

    lastName: Mapped[Optional[str]] = mapped_column(String, nullable=True)

    provider: Mapped[str] = mapped_column(String, default="local", nullable=False)

    role: Mapped[Role] = mapped_column(Enum(Role, name="Role"), default=Role.USER, nullable=False)

    token_version: Mapped[int] = mapped_column(
        Integer,
        default=0,
        server_default=text("0"),
        nullable=False,
    )

    avatar: Mapped[Optional[str]] = mapped_column(String, nullable=True)

    username: Mapped[Optional[str]] = mapped_column(String, unique=True, nullable=True)

    googleId: Mapped[Optional[str]] = mapped_column(String, unique=True, nullable=True)

    tokens: Mapped[list["Token"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )
