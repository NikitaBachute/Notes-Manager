from pydantic import BaseModel, Field
from uuid import UUID


class ProfileBase(BaseModel):
    username: str
    bio: str | None = None


class ProfileResponse(ProfileBase):
    id: UUID
    user_id: UUID


class ProfileUpdate(BaseModel):
    username: str | None = None
    bio: str | None = None
