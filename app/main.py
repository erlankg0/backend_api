from fastapi import FastAPI

from app.modules.users import router as users_router
from app.modules.email import router as emails_router
from app.modules.amenity import router as amenity_router

app = FastAPI()
app.include_router(users_router, prefix="/api")
app.include_router(emails_router, prefix="/api")
app.include_router(amenity_router, prefix="/api")

