from fastapi import APIRouter, Depends
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session
from sqlalchemy import select
from ..db.session import SessionLocal, Base, engine
from ..models.newsletter import Subscriber
from .auth import require_auth

router = APIRouter(prefix="/newsletter", tags=["newsletter"])
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class SubIn(BaseModel):
    email: EmailStr

@router.get("")
def list_subs(db: Session = Depends(get_db), user_id: int = Depends(require_auth)):
    return db.scalars(select(Subscriber)).all()

@router.post("")
def add_sub(data: SubIn, db: Session = Depends(get_db), user_id: int = Depends(require_auth)):
    s = Subscriber(email=data.email)
    db.add(s); db.commit(); db.refresh(s)
    return s
