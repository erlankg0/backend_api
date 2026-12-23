from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared import BaseService, BaseResponse
from .repository import ContractRoomRepository
from .schemas import ContractRoomCreate, ContractRoomResponse


class ContractRoomService(BaseService):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session=session)
        self.contract_room = ContractRoomRepository(session=session)

    async def get_by_code(self, *, code: str) -> BaseResponse:
        contract_room = await self.contract_room.get_by_code(code=code)
        if contract_room is None:
            raise self._not_found()
        return BaseResponse(data=contract_room)

    async def get(self, *, _id: str) -> BaseResponse[ContractRoomResponse]:
        contract_room = await self.contract_room.get_by_id(_id=_id)
        if contract_room is None:
            raise self._not_found()
        return BaseResponse(data=contract_room)

    async def list(self, *, query: dict) -> BaseResponse[list[ContractRoomResponse]]:
        page = query.get("page", 1)
        limit = query.get("limit", 100)
        contract_rooms, total = await self.contract_room.list(
            offset=(page - 1) * limit,
            limit=limit,
            title=query.get("title"),
            code=query.get("code"),
            room_id=query.get("room_id"),
        )
        return BaseResponse(data=contract_rooms, total=total, page=page, limit=limit)

    async def create(self, *, data: ContractRoomCreate):
        if await self.contract_room.get_by_name(title=data.title):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Contract room with this title already exists",
            )
        if await self.contract_room.get_by_code(code=data.code):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Contract room with this code already exists",
            )
        created = await self._save(lambda: self.contract_room.create(value=data))
        loaded = await self.contract_room.get_by_id(_id=created.id)
        return BaseResponse(data=loaded)

    async def remove(self, *, _id: str) -> dict[str, str]:
        contract_room = await self.contract_room.get_by_id(_id=_id)
        if contract_room is None:
            raise self._not_found()

        await self._delete(
            lambda: self.contract_room.delete(entity=contract_room),
            conflict_detail="Contract room could not be deleted: it is referenced by other records",
        )
        return {"message": "Contract room deleted successfully"}

    @staticmethod
    def _not_found() -> HTTPException:
        return HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Contract room not found",
        )
