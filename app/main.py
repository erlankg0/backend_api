from fastapi import FastAPI

from app.modules.agency import router as agency_router
from app.modules.amenity import router as amenity_router
from app.modules.contract import router as contract_router
from app.modules.contract_room import router as contract_room_router
from app.modules.country import router as country_router
from app.modules.email.router import router as emails_router
from app.modules.hotel.router import router as hotel_router
from app.modules.market import router as market_router
from app.modules.operator.router import router as operator_router
from app.modules.phone.router import router as phone_router
from app.modules.request.router import router as request_router
from app.modules.room.router import router as room_router
from app.modules.users import router as users_router

app = FastAPI()

app.include_router(users_router, prefix="/api")
app.include_router(emails_router, prefix="/api")
app.include_router(amenity_router, prefix="/api")
app.include_router(request_router, prefix="/api")
app.include_router(room_router, prefix="/api")
app.include_router(hotel_router, prefix="/api")
app.include_router(operator_router, prefix="/api")
app.include_router(phone_router, prefix="/api")
app.include_router(agency_router, prefix="/api")
app.include_router(contract_room_router, prefix="/api")
app.include_router(country_router, prefix="/api")
app.include_router(market_router, prefix="/api")
app.include_router(contract_router, prefix="/api")
