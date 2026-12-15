from app.shared import QueryParams, Currency
from .enum import BoardType, ContractStatus


class ContractQueryParams(QueryParams):
    agency_id: str | None
    hotel_id: str | None
    board: BoardType | None
    status: ContractStatus | None
    currency: Currency | None
