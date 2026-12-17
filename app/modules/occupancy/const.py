from typing import NotRequired

from app.shared import QueryParams


class OccupancyQueryParams(QueryParams):
    adults: NotRequired[int | None]
    children: NotRequired[int | None]
    babies: NotRequired[int | None]
