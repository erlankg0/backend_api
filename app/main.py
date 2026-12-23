from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

from .api import api_router

app = FastAPI(
    title="Utopia PMS API",
    version="0.0.1"
)

BASE_DIR = Path(__file__).resolve().parent


@app.get("/", include_in_schema=False)
async def root():
    return FileResponse(BASE_DIR / "static" / "index.html")


app.include_router(api_router)
