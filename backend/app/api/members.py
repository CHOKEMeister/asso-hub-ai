from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy import select
from ..db.session import SessionLocal, Base, engine
from ..models.member import Member
from .auth import require_auth

router = APIRouter(prefix="/members", tags=["members"])
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class MemberIn(BaseModel):
    first_name: str
    last_name: str
    phone: str|None = None
    address: str|None = None

@router.get("")
def list_members(db: Session = Depends(get_db), user_id: int = Depends(require_auth)):
    return db.scalars(select(Member)).all()

@router.post("")
def create_member(data: MemberIn, db: Session = Depends(get_db), user_id: int = Depends(require_auth)):
    m = Member(first_name=data.first_name, last_name=data.last_name, phone=data.phone, address=data.address)
    db.add(m); db.commit(); db.refresh(m)
    return m
