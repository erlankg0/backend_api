from fastapi import FastAPI

from .api import api_router

app = FastAPI(
    title="Utopia PMS API",
    version="0.0.1"
)

app.include_router(api_router)
