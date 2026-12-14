from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException

from app.shared import BaseService, QueryParams, BaseResponse
from .model import Operator
from .repository import OperatorRepository
from .schemas import OperatorCreate, OperatorResponse
from app.modules.hotel.model import Hotel
from app.modules.hotel.schemas import HotelResponse
from app.modules.email.model import Email
from app.modules.phone.model import Phone
from app.modules.email.schemas import EmailResponse


class OperatorService(BaseService):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session=session)
        self.operator = OperatorRepository(session=session)

    async def create(self, *, data: OperatorCreate) -> BaseResponse:
        if await self.operator.get_by_name(title=data.title):
            raise HTTPException(
                status_code=409,
                detail=f"Operator '{data.title}' already exists",
            )
        hotel = await self.session.get(Hotel, data.hotel_id)
        if hotel is None:
            raise HTTPException(status_code=404, detail="Hotel not found")

        emails = await self._load_related(Email, data.email_ids, "Email")
        phones = await self._load_related(Phone, data.phone_ids, "Phone")
        operator = Operator(
            title=data.title,
            hotels=[hotel],
            emails=emails,
            phones=phones,
        )
        operator = await self._save(lambda: self._add_operator(operator))
        return BaseResponse(
            data=OperatorResponse(
                id=operator.id,
                title=operator.title,
                hotels=[
                    HotelResponse(
                        id=hotel.id,
                        title=hotel.title,
                        description=hotel.description,
                        rooms=[],
                        operators=[],
                    )
                ],
                emails=[EmailResponse.model_validate(email) for email in emails],
            )
        )

    async def _add_operator(self, operator: Operator) -> Operator:
        self.session.add(operator)
        await self.session.flush()
        return operator

    async def _load_related(self, model, ids: list[str], name: str):
        if not ids:
            return []
        result = await self.session.scalars(select(model).where(model.id.in_(ids)))
        entities = list(result.all())
        found = {entity.id for entity in entities}
        missing = list(dict.fromkeys(item_id for item_id in ids if item_id not in found))
        if missing:
            raise HTTPException(status_code=404, detail=f"{name} not found: {', '.join(missing)}")
        return entities

    async def list(self, *, query: QueryParams):
        page = query.get("page", 1)
        limit = query.get("limit", 10)
        title = query.get("title")
        offset = (page - 1) * limit

        operators, total = await self.operator.list(
            title=title,
            limit=limit,
            offset=offset,
        )

        return BaseResponse(
            data=operators,
            total=total,
            limit=limit,
            page=page,
        )
