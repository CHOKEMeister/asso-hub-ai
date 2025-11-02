from jose import jwt, JWTError
from passlib.hash import bcrypt
import os, datetime

JWT_SECRET = os.getenv("JWT_SECRET", "devsecret")
ALG = "HS256"

def hash_password(p): return bcrypt.hash(p)
def verify_password(p, h): return bcrypt.verify(p, h)

def create_token(sub: str):
    payload = {"sub": sub, "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=12)}
    return jwt.encode(payload, JWT_SECRET, algorithm=ALG)

def decode_token(token: str):
    try:
        return jwt.decode(token, JWT_SECRET, algorithms=[ALG])
    except JWTError:
        return None
