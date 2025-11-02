from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy import select
from ..db.session import SessionLocal, Base, engine
from ..models.event import Event
from .auth import require_auth

router = APIRouter(prefix="/events", tags=["events"])
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class EventIn(BaseModel):
    title: str
    description: str|None = None
    starts_at: str
    ends_at: str
    location: str|None = None
    capacity: int = 0
    published: bool = False

@router.get("")
def list_events(db: Session = Depends(get_db), user_id: int = Depends(require_auth)):
    return db.scalars(select(Event)).all()

@router.post("")
def create_event(data: EventIn, db: Session = Depends(get_db), user_id: int = Depends(require_auth)):
    e = Event(title=data.title, description=data.description, starts_at=data.starts_at, ends_at=data.ends_at, location=data.location, capacity=data.capacity, published=data.published)
    db.add(e); db.commit(); db.refresh(e)
    return e
