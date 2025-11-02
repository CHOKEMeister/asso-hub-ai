from fastapi import APIRouter, HTTPException, Depends, Header
from pydantic import BaseModel, EmailStr, constr
from sqlalchemy.orm import Session
from ..db.session import SessionLocal, Base, engine
from ..models.user import User
from ..core.security import hash_password, verify_password, create_token, decode_token
from sqlalchemy import select

router = APIRouter(prefix="/auth", tags=["auth"])
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class Signup(BaseModel):
    email: EmailStr
    password: constr(min_length=6)

class Login(BaseModel):
    email: EmailStr
    password: str

@router.post("/signup")
def signup(data: Signup, db: Session = Depends(get_db)):
    if db.scalar(select(User).where(User.email==data.email)):
        raise HTTPException(400, "Email déjà utilisé")
    u = User(email=data.email, password_hash=hash_password(data.password))
    db.add(u); db.commit()
    return {"status":"ok"}

@router.post("/login")
def login(data: Login, db: Session = Depends(get_db)):
    u = db.scalar(select(User).where(User.email==data.email))
    if not u or not verify_password(data.password, u.password_hash):
        raise HTTPException(401, "Identifiants invalides")
    token = create_token(str(u.id))
    return {"access_token": token, "token_type":"bearer"}

def require_auth(authorization: str|None = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401, "Missing token")
    token = authorization.split(" ",1)[1]
    payload = decode_token(token)
    if not payload:
        raise HTTPException(401, "Invalid token")
    return int(payload["sub"])
