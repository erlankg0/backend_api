import enum


class PriceSource(str, enum.Enum):
    DERIVED = "DERIVED"
    MANUAL = "MANUAL"
