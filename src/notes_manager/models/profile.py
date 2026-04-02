from src.notes_manager.db.base import Base
from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid

class Profile(Base):
    __tablename__="profiles"

    id=Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    username=Column(String, unique=True)
    bio=Column(String, default="Hello, I am a new user!")

    user_id=Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)

    user=relationship("User", back_populates="profile")

