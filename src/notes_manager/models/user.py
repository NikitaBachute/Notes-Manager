from src.notes_manager.db.base import Base
from sqlalchemy.orm import relationship
from sqlalchemy import Column, String, DateTime, func
from sqlalchemy.dialects.postgresql import UUID
import uuid

class User(Base):
    __tablename__="users"

    id=Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name=Column(String, nullable=False)
    email=Column(String, nullable=False, unique=True)
    created_at=Column(DateTime(timezone=True), server_default=func.now())

    profile=relationship("Profile", uselist=False, back_populates="user", cascade="all, delete-orphan")
    posts=relationship("Post", back_populates="user", cascade="all, delete-orphan")