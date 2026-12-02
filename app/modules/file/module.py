from app.shared import generate_ulid, Base
from typing import TYPE_CHECKING, Optional

from sqlalchemy import Index, String, UniqueConstraint, ForeignKey, and_, text
from sqlalchemy.orm import Mapped, foreign, mapped_column, relationship

if TYPE_CHECKING:
    from app.modules.room.model import Room


class File(Base):
    __tablename__ = "File"

    id: Mapped[str] = mapped_column(
        String(26),
        primary_key=True,
        default=generate_ulid,
    )

    public_id: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False,
    )

    url: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )

    format: Mapped[Optional[str]] = mapped_column(
        String,
        nullable=True,
    )

    type: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )


class FileRelation(Base):
    __tablename__ = "FileRelation"

    id: Mapped[str] = mapped_column(
        String(26),
        primary_key=True,
        default=generate_ulid,
    )

    file_id: Mapped[str] = mapped_column(
        String(26),
        ForeignKey("File.id", ondelete="CASCADE", name="fk_FileRelation_file_id_File"),
        nullable=False,
    )

    entity_id: Mapped[str] = mapped_column(
        String(26),
        nullable=False,
    )

    entity_type: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )

    purpose: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )

    position: Mapped[int] = mapped_column(
        default=0,
        server_default=text("0"),
        nullable=False,
    )

    file: Mapped["File"] = relationship()

    room: Mapped[Optional["Room"]] = relationship(
        "Room",
        primaryjoin=lambda: and_(
            Base.metadata.tables["Room"].c.id == foreign(FileRelation.entity_id),
            FileRelation.entity_type == "Room",
        ),
        back_populates="file_relations",
    )

    __table_args__ = (
        UniqueConstraint(
            "file_id",
            "entity_id",
            "entity_type",
            "purpose",
            name="uq_FileRelation_file_entity_type_purpose",
        ),
        Index(
            "ix_FileRelation_entity_scope",
            "entity_type",
            "entity_id",
            "purpose",
            "position",
        ),
    )
