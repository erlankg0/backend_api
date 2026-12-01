from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field
from datetime import datetime

from app.modules.users.model import Role


class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    firstName: Optional[str] = None
    lastName: Optional[str] = None
    username: Optional[str] = Field(default=None, min_length=3, max_length=50)
    
class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    firstName: Optional[str] = None
    lastName: Optional[str] = None
    username: Optional[str] = Field(default=None, min_length=3, max_length=50)
    avatar: Optional[str] = None


class UserResponse(BaseModel):
    id: str
    email: Optional[EmailStr]
    firstName: Optional[str]
    lastName: Optional[str]
    username: Optional[str]
    avatar: Optional[str]
    provider: str
    role: Role
    createdAt: datetime

    model_config = ConfigDict(from_attributes=True)
