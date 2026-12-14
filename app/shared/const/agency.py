import enum


class AgencyType(str, enum.Enum):
    AGENCY = "AGENCY"
    COMPANY = "COMPANY"
    INDIVIDUAL = "INDIVIDUAL"
    SOURCE = "SOURCE"
    WALKING = "WALKING"
