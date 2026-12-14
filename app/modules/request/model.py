from sqlalchemy import Enum, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.shared import BaseModel
from app.modules.room import Room

from .enum import RequestKey


class Request(BaseModel):
    __tablename__ = "Request"

    title: Mapped[str] = mapped_column(String, unique=True, nullable=False)

    icon: Mapped[RequestKey] = mapped_column(
        Enum(RequestKey, name="request_key"),
        nullable=False,
    )

    rooms: Mapped[list["Room"]] = relationship(
        secondary="room_requests",
        back_populates="requests",
    )
