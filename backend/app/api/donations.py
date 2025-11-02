from fastapi import APIRouter, Depends
from pydantic import BaseModel, EmailStr, condecimal
from sqlalchemy.orm import Session
from sqlalchemy import select
from ..db.session import SessionLocal, Base, engine
from ..models.donation import Donation
from .auth import require_auth

router = APIRouter(prefix="/donations", tags=["donations"])
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class DonationIn(BaseModel):
    donor_name: str
    email: EmailStr
    amount: condecimal(gt=0)
    message: str|None = None

@router.get("")
def list_donations(db: Session = Depends(get_db), user_id: int = Depends(require_auth)):
    return db.scalars(select(Donation)).all()

@router.post("")
def create_donation(data: DonationIn, db: Session = Depends(get_db), user_id: int = Depends(require_auth)):
    d = Donation(donor_name=data.donor_name, email=data.email, amount=data.amount, message=data.message)
    db.add(d); db.commit(); db.refresh(d)
    return d
