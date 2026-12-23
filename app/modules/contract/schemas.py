from pydantic import BaseModel, Field, ConfigDict

from app.shared import ULIDStr, Currency, DateType
from .enum import BoardType, ContractStatus


class ContractCreate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
    )

    title: str = Field(
        min_length=5,
        max_length=100,
        examples=["Winter 2026", "Summer 2027"],
    )

    hotel_id: ULIDStr = Field(
        description="The hotel associated with this contract.",
    )

    agency_id: ULIDStr = Field(
        description="The agency associated with this contract.",
    )

    board_type: BoardType = Field(
        description="BoardType",
        default=BoardType.AI
    )

    status: ContractStatus = Field(
        description="Contract Status",
        default=ContractStatus.DRAFT
    )

    currency: Currency = Field(
        description="Currency of Contract",
        default=Currency.EUR
    )

    sales_start: DateType

    sales_end: DateType

    check_in: DateType

    check_out: DateType


class ContractResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: ULIDStr
    title: str
    hotel_id: ULIDStr
    agency_id: ULIDStr
    board_type: BoardType
    status: ContractStatus
    currency: Currency
    sales_start: DateType
    sales_end: DateType
    check_in: DateType
    check_out: DateType
