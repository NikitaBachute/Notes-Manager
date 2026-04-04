from pydantic import BaseModel, Field

class TagCreate(BaseModel):
    name: str = Field(min_length=2, max_length=30)

class TagResponse:
    name: str
    tags: list[TagCreate]
