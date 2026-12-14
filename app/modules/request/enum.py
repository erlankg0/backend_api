import enum


class RequestKey(str, enum.Enum):
    TOWEL = "TOWEL"
    PILLOW = "PILLOW"
    WATER = "WATER"
    CLEANING = "CLEANING"
    BREAKFAST = "BREAKFAST"
    ROOM_SERVICE = "ROOM_SERVICE"
    EXTRA_BED = "EXTRA_BED"
    BABY_COT = "BABY_COT"
    TAXI = "TAXI"
    LATE_CHECKOUT = "LATE_CHECKOUT"
