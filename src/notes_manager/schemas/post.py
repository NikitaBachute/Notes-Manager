from pydantic import BaseModel, Field
from uuid import UUID

class PostBase(BaseModel):
    title: str = Field(min_length=8, max_length=50)
    content: str = Field(min_length=8, max_length=300)

class PostResponse(PostBase):
    id: UUID

class GetPostsResponse(BaseModel):
    posts: list[PostBase]

