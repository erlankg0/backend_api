from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from .model import Email

class EmailRepository():
    session: AsyncSession
    
    def __init__(self, session: AsyncSession):
        self.session = session
        
    async def create():
        email = Email