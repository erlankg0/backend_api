from .enum import EmailCategory

from sqlalchemy import Enum, String, Boolean
from app.shared import Base, TimestampMixin
from sqlalchemy.orm import Mapped, mapped_column

class Email(Base, TimestampMixin):
    
    __tablename__ = "Email"
    
    title: Mapped[str] = mapped_column(
        String,
        nullable=False
    )
    
    
    email: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False
    )
    

    category: Mapped[EmailCategory] = mapped_column(
        Enum(EmailCategory),
        default=EmailCategory.GENERAL,
        nullable=False
    )
    
    is_primary: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )
    
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )