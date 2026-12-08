from decimal import Decimal

from app.shared import Base, TimestampMixin, Currency, PaymentType, AgencyType
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Numeric, Enum, Boolean


class Agency(Base, TimestampMixin):
    __tablename__ = 'Agency'

    title: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False,
    )

    code: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False
    )

    credit_limit: Mapped[Decimal] = mapped_column(
        Numeric(12,2),
        default=Decimal("0.00"),
        nullable=False
    )

    commission_rate: Mapped[Decimal] = mapped_column(
        Numeric(5,2),
        default=Decimal('0.00'),
        nullable=False
    )

    currency: Mapped[Currency] = mapped_column(
        Enum(Currency),
        default=Currency.EUR,
        nullable=False
    )

    paymentType: Mapped[PaymentType] = mapped_column(
        Enum(PaymentType),
        default=PaymentType.PREPAYMENT,
        nullable=False
    )

    agencyType: Mapped[AgencyType] = mapped_column(
        Enum(AgencyType),
        default=AgencyType.AGENCY,
        nullable=False
    )

    is_blacklist: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True
    )

    is_internet_agency: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False
    )




