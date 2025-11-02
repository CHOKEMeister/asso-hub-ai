from sqlalchemy import Column, Integer, String, DateTime, func, Boolean
from ..db.session import Base

class Subscriber(Base):
    __tablename__ = "subscribers"
    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True, nullable=False)
    confirmed = Column(Boolean, default=False)
    created_at = Column(DateTime, server_default=func.now())
