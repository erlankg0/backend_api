from collections.abc import Sequence

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.modules.amenity.model import Amenity
from app.modules.file import File, FileRelation
from app.modules.hotel.model import Hotel
from app.modules.request.model import Request
from app.shared import BaseRepository

from .model import Room
from .schemas import RoomCreate, RoomResponse


class RelatedEntityNotFound(LookupError):
    def __init__(self, entity: str, ids: Sequence[str]) -> None:
        self.entity = entity
        self.ids = tuple(ids)
        super().__init__(f"{entity} not found: {', '.join(self.ids)}")


class RoomRepository(BaseRepository[Room, RoomCreate, RoomResponse]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session, Room)

    @staticmethod
    def _with_relations(statement):
        return statement.options(
            selectinload(Room.amenities),
            selectinload(Room.requests),
            selectinload(Room.file_relations).selectinload(FileRelation.file),
        )

    async def get(self, *, _id: str) -> Room | None:
        statement = self._with_relations(
            select(Room).where(Room.id == _id)
        )
        result = await self.session.scalars(statement)
        return result.first()

    async def list(
        self,
        *,
        offset: int = 0,
        limit: int = 10,
        title: str | None = None,
        hotel_id: str | None = None,
    ) -> tuple[list[Room], int]:
        filters = []
        if title:
            filters.append(Room.title.ilike(f"%{title}%"))
        if hotel_id:
            filters.append(Room.hotel_id == hotel_id)

        statement = self._with_relations(select(Room))
        count_statement = select(func.count()).select_from(Room)
        if filters:
            statement = statement.where(*filters)
            count_statement = count_statement.where(*filters)

        result = await self.session.scalars(
            statement.offset(offset).limit(limit)
        )
        total = await self.session.scalar(count_statement)
        return list(result.all()), total or 0

    async def create(self, *, value: RoomCreate) -> Room:
        payload = value.model_dump(
            exclude={"amenity_ids", "request_ids", "files"}
        )

        hotel = await self.session.get(Hotel, payload["hotel_id"])
        if hotel is None:
            raise RelatedEntityNotFound("Hotel", [payload["hotel_id"]])

        amenities = await self._load_entities(
            model=Amenity,
            ids=value.amenity_ids,
            entity_name="Amenity",
        )
        requests = await self._load_entities(
            model=Request,
            ids=value.request_ids,
            entity_name="Request",
        )
        files = await self._load_entities(
            model=File,
            ids=[item.file_id for item in value.files],
            entity_name="File",
        )
        file_ids = {file.id for file in files}
        missing_file_ids = sorted(
            {item.file_id for item in value.files} - file_ids
        )
        if missing_file_ids:
            raise RelatedEntityNotFound("File", missing_file_ids)

        room = Room(
            **payload,
            hotel=hotel,
            amenities=amenities,
            requests=requests,
        )
        self.session.add(room)
        await self.session.flush()

        room.file_relations = [
            FileRelation(
                file_id=item.file_id,
                entity_id=room.id,
                entity_type="Room",
                purpose=item.purpose,
                position=item.position,
            )
            for item in value.files
        ]
        await self.session.flush()
        return room

    async def _load_entities(self, *, model, ids: Sequence[str], entity_name: str):
        unique_ids = list(dict.fromkeys(ids))
        if not unique_ids:
            return []

        result = await self.session.scalars(
            select(model).where(model.id.in_(unique_ids))
        )
        entities = list(result.all())
        found_ids = {entity.id for entity in entities}
        missing_ids = [item_id for item_id in unique_ids if item_id not in found_ids]
        if missing_ids:
            raise RelatedEntityNotFound(entity_name, missing_ids)
        return entities
