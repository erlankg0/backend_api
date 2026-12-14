import enum


class EmailCategory(str, enum.Enum):
    GENERAL = "GENERAL"
    GUEST_RELATION = "GUEST_RELATION"
    CONTACT = "CONTACT"
    STOP_SALE = "STOP_SALE"
    INFO = "INFO"
    OTHER = "OTHER"
