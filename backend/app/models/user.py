from sqlalchemy import Column, String, Integer, Boolean, DateTime
from sqlalchemy.dialects.postgresql import UUID
import uuid
from datetime import datetime, timezone
from app.db.base import Base

class User(Base):
    __tablename__ = "users"
    id=Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    username=Column(String, unique=True, nullable=False)
    email=Column(String, unique=True, nullable=False)
    hashed_password=Column(String, nullable=False)
    country=Column(String, nullable=True)
    score=Column(Integer,default=100, nullable=False)
    online=Column(Boolean, default=True, nullable=False) 
    created_at=Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))