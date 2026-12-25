import os
import time
from collections import defaultdict
from datetime import datetime, timedelta, timezone

import bcrypt
import jwt
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from .db import User, get_db

SECRET = os.getenv("JWT_SECRET", "dev-only-secret-change-me-before-deploying")
router = APIRouter(prefix="/auth", tags=["auth"])
bearer = HTTPBearer()

class Credentials(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=64)

def token_for(user: User) -> dict:
    exp = datetime.now(timezone.utc) + timedelta(hours=2)
    return {"access_token": jwt.encode({"sub": str(user.id), "exp": exp}, SECRET, "HS256")}

@router.post("/register", status_code=201)
def register(c: Credentials, db: Session = Depends(get_db)):
    if db.scalar(select(User).where(User.email == c.email.lower())):
        raise HTTPException(409, "Email already registered")
    hashed = bcrypt.hashpw(c.password.encode()[:72], bcrypt.gensalt()).decode()
    user = User(email=c.email.lower(), password_hash=hashed)
    db.add(user)
    db.commit()
    return token_for(user)

attempts: dict[str, list[float]] = defaultdict(list)

def limit_login(request: Request):
    """Allow 5 login attempts per minute per IP (in memory, single process)."""
    ip, now = request.client.host, time.time()
    attempts[ip] = [t for t in attempts[ip] if now - t < 60]
    if len(attempts[ip]) >= 5:
        raise HTTPException(429, "Too many attempts. Try again in a minute")
    attempts[ip].append(now)

@router.post("/login", dependencies=[Depends(limit_login)])
def login(c: Credentials, db: Session = Depends(get_db)):
    user = db.scalar(select(User).where(User.email == c.email.lower()))
    if not user or not bcrypt.checkpw(c.password.encode()[:72], user.password_hash.encode()):
        raise HTTPException(401, "Wrong email or password")
    return token_for(user)

def current_user(cred: HTTPAuthorizationCredentials = Depends(bearer), db: Session = Depends(get_db)) -> User:
    try:
        user_id = int(jwt.decode(cred.credentials, SECRET, algorithms=["HS256"])["sub"])
    except (jwt.PyJWTError, KeyError, ValueError):
        raise HTTPException(401, "Invalid or expired token")
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(401, "User not found")
    return user
