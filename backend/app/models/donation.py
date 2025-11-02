from sqlalchemy import Column, Integer, String, DateTime, func, Numeric
from ..db.session import Base

class Donation(Base):
    __tablename__ = "donations"
    id = Column(Integer, primary_key=True)
    donor_name = Column(String)
    email = Column(String)
    amount = Column(Numeric(10,2), nullable=False)
    message = Column(String)
    created_at = Column(DateTime, server_default=func.now())
