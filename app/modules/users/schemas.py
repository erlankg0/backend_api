from pydantic import BaseModel, EmailStr
from datetime import datetime


class UserCreate(BaseModel):
    email: EmailStr
    password: str
    firstName: str | None
    lastName: str | None
    username: str | None
    
class UserUpdate(BaseModel):
    firstName: str | None = None
    lastName: str | None = None
    username: str | None = None
    avatar: str | None = None


class UserResponse(BaseModel):
    id: str
    email: EmailStr | None
    firstName: str | None
    lastName: str | None
    username: str | None
    avatar: str | None
    provider: str
    role: str
    createdAt: datetime

    model_config = {
        "from_attributes": True
    }