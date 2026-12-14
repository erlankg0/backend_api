from sqlalchemy import String, Enum, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.shared import BaseModel, TimestampMixin
from app.modules.operator import operator_phones

from .enum import PhoneCategory


class Phone(BaseModel, TimestampMixin):
    __tablename__ = "Phone"
    

    phone: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False
    )
    
    title: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )
    
    category: Mapped[PhoneCategory] = mapped_column(
        Enum(PhoneCategory),
        default=PhoneCategory.GENERAL,
        nullable=False
    )
    
    is_primary: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
        )
        
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    operators: Mapped[list["Operator"]] = relationship(
        secondary=operator_phones,
        back_populates="phones",
    )