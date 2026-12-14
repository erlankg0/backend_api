import enum


class Currency(str, enum.Enum):
    EUR = "EUR"
    USD = "USD"
    TRY = "TRY"
    RUB = "RUB"
    KGZ = "KGZ"
    KZ = "KZ"
