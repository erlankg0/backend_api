from typing import NotRequired, TypedDict


class QueryParams(TypedDict):
    _id: NotRequired[str | None]
    title: NotRequired[str | None]
    page: NotRequired[int]
    limit: NotRequired[int]
