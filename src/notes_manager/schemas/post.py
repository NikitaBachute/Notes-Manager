from pydantic import BaseModel, Field
from src.notes_manager.schemas.tag import TagCreate
from uuid import UUID

class PostBase(BaseModel):
    title: str = Field(min_length=8, max_length=50)
    content: str = Field(min_length=8, max_length=300)
    tags: list[TagCreate]

class PostResponse(PostBase):
    id: UUID

class GetPostsResponse(BaseModel):
    posts: list[PostBase]

