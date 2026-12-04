from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String
from ..lib import generate_ulid

class Base(DeclarativeBase):
    
    id: Mapped[str] = mapped_column(
        String(26),
        default=generate_ulid,
        primary_key=True
    )

    
