from datetime import date
from typing import Generic, TypeVar, Optional, Annotated

from pydantic import BaseModel, StringConstraints, Field

T = TypeVar("T")


class BaseResponse(BaseModel, Generic[T]):
    data: T
    total: Optional[int] = None
    limit: Optional[int] = None
    page: Optional[int] = None


ULIDStr = Annotated[
    str,
    StringConstraints(
        min_length=26,
        max_length=26,
        pattern=r"^[0-9A-HJKMNP-TV-Z]{26}$",
    ),
]

DateType = Annotated[
    date,
    Field(description="Date in YYYY-MM-DD format"),
]