from fastapi import FastAPI

from app.modules.users import router as users_router
from app.modules.email import router as emails_router
from app.modules.amenity import router as amenity_router
from app.modules.request import router as request_router
from app.modules.room.router import router as room_router
from app.modules.hotel.router import router as hotel_router

app = FastAPI()
app.include_router(users_router, prefix="/api")
app.include_router(emails_router, prefix="/api")
app.include_router(amenity_router, prefix="/api")
app.include_router(request_router, prefix="/api")
app.include_router(room_router, prefix="/api")
app.include_router(hotel_router, prefix="/api")
