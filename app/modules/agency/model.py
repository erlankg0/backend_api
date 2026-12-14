from decimal import Decimal

from app.shared import BaseModel, TimestampMixin, Currency, PaymentType, AgencyType
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Numeric, Enum, Boolean, UniqueConstraint, ForeignKey


class Agency(BaseModel, TimestampMixin):
    __tablename__ = 'Agency'

    __table_args__ = (
        UniqueConstraint("operator_id", "title", name="uq_agency_operator_title"),
    )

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
        Numeric(12, 2),
        default=Decimal("0.00"),
        nullable=True
    )

    commission_rate: Mapped[Decimal] = mapped_column(
        Numeric(5, 2),
        default=Decimal('0.00'),
        nullable=True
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

    apply_call_center: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False
    )

    apply_online: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False
    )

    apply_extra_service: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False
    )

    operator_id: Mapped[str] = mapped_column(
        ForeignKey("Operator.id", ondelete="CASCADE"),
        nullable=False,
    )
    operator: Mapped["Operator"] = relationship(back_populates="agencies")

    contracts: Mapped[list["Contract"]] = relationship(
        back_populates="hotel"
    )
