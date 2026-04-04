from src.notes_manager.db.base import Base
from sqlalchemy.orm import relationship
from sqlalchemy import Column, String, DateTime, func, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
import uuid

class Post(Base):
    __tablename__="posts"

    id=Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title=Column(String, nullable=False, unique=True)
    content=Column(String, nullable=False)
    created_at=Column(DateTime(timezone=True), server_default=func.now())

    user_id=Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)

    user=relationship("User", back_populates="posts")
    tags=relationship("Tag", secondary="post_tags", back_populates="posts")