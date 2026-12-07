from fastapi import FastAPI

# Load every model referenced by string-based SQLAlchemy relationships before
# the first request can trigger mapper configuration.
from app.modules.hotel.model import Hotel  # noqa: F401
from app.modules.request.model import Request  # noqa: F401
from app.modules.users import router as users_router
from app.modules.email import router as emails_router
from app.modules.amenity import router as amenity_router

app = FastAPI()
app.include_router(users_router, prefix="/api")
app.include_router(emails_router, prefix="/api")
app.include_router(amenity_router, prefix="/api")
