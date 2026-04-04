from src.notes_manager.db.base import Base
from sqlalchemy.orm import relationship
from sqlalchemy import Column, String
from sqlalchemy.dialects.postgresql import UUID
import uuid

class Tag(Base):
    __tablename__="tags"

    id=Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name=Column(String, unique=True, nullable=False)

    posts=relationship("Post", secondary="post_tags", back_populates="tags")

