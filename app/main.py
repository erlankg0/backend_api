from fastapi import FastAPI
from sqlalchemy import text

from app.shared.database.session import engine
from app.modules.users.router import router as users_router

app = FastAPI()
app.include_router(users_router, prefix="/api/v1")

@app.get('/db-check')
async def check():
    async with engine.connect() as connection:
        result = await connection.execute(text("SELECT 1"))
        
        return  {
            "status": "connected",
            "result": result.scalar()

        }
