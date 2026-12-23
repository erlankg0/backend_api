from fastapi import APIRouter, Depends

from app.modules.agency import router as agency_router
from app.modules.amenity import router as amenity_router
from app.modules.contarct_period import router as period_router
from app.modules.contract import router as contract_router
from app.modules.contract_price.model import ContractPrice  # noqa: F401
from app.modules.contract_rate.model import ContractRate  # noqa: F401
from app.modules.contract_room import router as contract_room_router
from app.modules.country import router as country_router
from app.modules.email.router import router as emails_router
from app.modules.hotel.router import router as hotel_router
from app.modules.market import router as market_router
from app.modules.occupancy import router as occupancy_router
from app.modules.occupancy_rule.model import OccupancyRule  # noqa: F401
from app.modules.occupancy_rule.model_rule_item import OccupancyRuleItem  # noqa: F401
from app.modules.operator.router import router as operator_router
from app.modules.phone.router import router as phone_router
from app.modules.request.router import router as request_router
from app.modules.room.router import router as room_router
from app.modules.users import auth_router as auth_router, router as users_router
from app.modules.users.security import get_current_user


api_router = APIRouter(prefix="/api/v1", dependencies=[Depends(get_current_user)])

routers = [
    agency_router,
    amenity_router,
    request_router,
    period_router,
    contract_router,
    contract_room_router,
    room_router,
    market_router,
    country_router,
    emails_router,
    hotel_router,
    operator_router,
    phone_router,
    users_router,
    occupancy_router
]

for router in routers:
    api_router.include_router(router)
