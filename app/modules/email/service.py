from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

class EmailService():
    def __init__(self, session: AsyncSession):
        pass