from typing import Any, Generic, TypeVar

from pydantic import BaseModel
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared import BaseResponse
from app.shared.database.basemodel import BaseModel

ModelT = TypeVar("ModelT", bound=BaseModel)
ResponseT = TypeVar("ResponseT", bound=BaseModel)
CreateSchemaT = TypeVar("CreateSchemaT", bound=BaseModel)


class BaseRepository(Generic[ModelT, CreateSchemaT, ResponseT]):
    """Common async CRUD operations for repositories backed by one SQLAlchemy model."""

    def __init__(self, session: AsyncSession, model: type[ModelT]) -> None:
        self.session = session
        self.model = model

    async def list(
            self,
            *,
            offset: int = 0,
            limit: int = 10,
    ) -> tuple[list[ResponseT], int]:
        statement = select(self.model).offset(offset).limit(limit)
        count_statement = select(func.count()).select_from(self.model)

        result = await self.session.scalars(statement)
        total = await self.session.scalar(count_statement)
        return list(result.all()), total or 0

    async def get(self, *, _id: str) -> BaseResponse[ResponseT] | None:
        return await self.session.get(self.model, _id)

    async def get_by_name(self, *, title: str) -> ModelT | None:
        title_column = getattr(self.model, "title", None)
        if title_column is None:
            raise AttributeError(
                f"{self.model.__name__} does not have a title column"
            )

        statement = select(self.model).where(title_column == title)
        result = await self.session.scalars(statement)
        return result.first()

    async def create(self, *, value: CreateSchemaT) -> ResponseT:
        entity = self.model(**value.model_dump())
        self.session.add(entity)
        await self.session.flush()
        return entity

    async def update(
            self,
            *,
            entity: ModelT,
            values: dict[str, Any],
    ) -> ResponseT:
        for field, value in values.items():
            setattr(entity, field, value)
        await self.session.flush()
        return entity

    async def delete(self, *, entity: ModelT) -> None:
        await self.session.delete(entity)
        await self.session.flush()
