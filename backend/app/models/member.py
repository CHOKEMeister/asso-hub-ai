from sqlalchemy import Column, Integer, String, Date, ForeignKey, DateTime, func, Boolean
from ..db.session import Base

class Member(Base):
    __tablename__ = "members"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    first_name = Column(String)
    last_name = Column(String)
    phone = Column(String)
    address = Column(String)
    active = Column(Boolean, default=True)
    joined_at = Column(DateTime, server_default=func.now())
