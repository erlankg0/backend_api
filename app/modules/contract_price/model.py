from sqlalchemy import Float
from sqlalchemy.orm import Mapped, mapped_column

from app.shared import BaseModel, TimestampMixin


class ContractPrice(BaseModel, TimestampMixin):
    price: Mapped[int] = mapped_column(
        Float,
        default=0.0,
        nullable=False
    )

