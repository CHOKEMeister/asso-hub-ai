from sqlalchemy import Column, Integer, String, DateTime, func, Boolean, Text
from ..db.session import Base

class Event(Base):
    __tablename__ = "events"
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    description = Column(Text)
    starts_at = Column(DateTime, nullable=False)
    ends_at = Column(DateTime, nullable=False)
    location = Column(String)
    capacity = Column(Integer, default=0)
    published = Column(Boolean, default=False)
    created_at = Column(DateTime, server_default=func.now())
