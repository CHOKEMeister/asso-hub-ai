from sqlalchemy import Column, Integer, String, DateTime, func, Boolean
from ..db.session import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    role = Column(String, default="member")  # member | admin | staff
    active = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=func.now())
