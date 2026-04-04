from src.notes_manager.db.base import Base
from sqlalchemy.orm import relationship
from sqlalchemy import Column, ForeignKey
from sqlalchemy.dialects.postgresql import UUID

class PostTag(Base):
    __tablename__="post_tags"

    post_id=Column(UUID(as_uuid=True), ForeignKey("posts.id"), primary_key=True)
    tag_id=Column(UUID(as_uuid=True), ForeignKey("tags.id"), primary_key=True)