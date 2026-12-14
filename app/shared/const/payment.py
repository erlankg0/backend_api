import enum


class PaymentType(str, enum.Enum):
    CASH = "CASH"
    PREPAYMENT = "PREPAYMENT"
    CREDIT = "CREDIT"
    CASH_BY_GUEST = "CASH_BY_GUEST"
