from typing import Generic, TypeVar, Optional

from pydantic import BaseModel

T = TypeVar("T")


class BaseResponse(BaseModel, Generic[T]):
    data: T
    total: Optional[int] = None
    limit: Optional[int] = None
    page: Optional[int] = None
