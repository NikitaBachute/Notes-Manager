from pydantic import BaseModel, EmailStr
from uuid import UUID
from datetime import datetime
from src.notes_manager.schemas.profile import ProfileBase


class UserBase(BaseModel):
    name: str
    email: EmailStr

class UserResponse(UserBase):
    id: UUID

class UserProfileResponse(UserResponse):
    profile: ProfileBase | None