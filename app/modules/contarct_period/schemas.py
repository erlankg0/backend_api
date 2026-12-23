from pydantic import BaseModel, ConfigDict, Field

from app.shared import ULIDStr, DateType


class ContractPeriodCreate(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

    title: str = Field(
        description="Названия периода",
        examples=["Апрель", '01.04 - 19.04 Период']
    )

    contract_id: ULIDStr

    start_date: DateType
    end_date: DateType


class ContractPeriodResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: ULIDStr
    title: str
    start_date: DateType
    end_date: DateType
