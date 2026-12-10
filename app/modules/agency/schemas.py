from decimal import Decimal

from pydantic import Field, BaseModel, ConfigDict
from app.shared import AgencyType, PaymentType, Currency, ULIDStr
from ..operator.schemas import OperatorResponse


class AgencyCreate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
        validate_by_name=True,
        validate_by_alias=True,
    )
    title: str = Field(
        description="Названия Агенство",
        min_length=3,
        max_length=100,
        examples=["Odeon CIS", "ANEX EU"]
    )

    code: str = Field(
        description="Короткое названия",
        min_length=3,
        max_length=10
    )

    credit_limit: Decimal = Field(
        description="Кредитный лимит"
    )

    commission_rate: Decimal = Field(
        description="% комиссия с продаж"
    )

    agencyType: AgencyType = Field(
        description="Тип агенств",
        examples=[AgencyType.AGENCY, AgencyType.INDIVIDUAL]
    )

    currency: Currency = Field(
        description="Валюта оплаты",
        examples=[Currency.EUR, Currency.USD]
    )

    paymentType: PaymentType = Field(
        description="Тип оплаты",
        examples=[PaymentType.PREPAYMENT, PaymentType.CREDIT]
    )

    is_blacklist: bool = Field(
        description="Чёрный список"
    )

    is_active: bool = Field(
        description="Активный ?"
    )

    is_internet_agency: bool = Field(
        description="Онлайн агенство"
    )

    apply_call_center: bool = Field(
        description="Call center"
    )

    apply_online: bool = Field(
        description="Онлайн продажи"
    )

    apply_extra_service: bool = Field(
        description="Сторонние сервисы"
    )

    operator_id: ULIDStr


class AgencyUpdate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
        validate_by_name=True,
        validate_by_alias=True,
    )

    title: str | None = Field(default=None, min_length=3, max_length=100)
    code: str | None = Field(default=None, min_length=3, max_length=10)
    credit_limit: Decimal | None = None
    commission_rate: Decimal | None = None
    agencyType: AgencyType | None = None
    currency: Currency | None = None
    paymentType: PaymentType | None = None
    is_blacklist: bool | None = None
    is_active: bool | None = None
    is_internet_agency: bool | None = None
    apply_call_center: bool | None = None
    apply_online: bool | None = None
    apply_extra_service: bool | None = None
    operator_id: str | None = Field(default=None, min_length=26, max_length=26)


class AgencyResponse(BaseModel):
    id: str
    title: str
    code: str
    agencyType: AgencyType
    currency: Currency
    paymentType: PaymentType
    is_blacklist: bool
    is_active: bool
    is_internet_agency: bool
    apply_call_center: bool
    apply_online: bool
    apply_extra_service: bool
    operator: OperatorResponse
    credit_limit: Decimal
    commission_rate: Decimal
