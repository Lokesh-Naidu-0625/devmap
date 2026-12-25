from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from . import ai, auth
from .db import Developer, get_db, init_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(title="DevMap", lifespan=lifespan)
app.include_router(auth.router)

class DeveloperOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    city: str
    lat: float
    lng: float
    skills: list[str]
    years: int
    product: str
    is_private: bool
    github_url: str | None = None

class MatchIn(BaseModel):
    checklist: list[str] = Field(min_length=1, max_length=10)

@app.get("/")
def home():
    return FileResponse(Path(__file__).parent / "static" / "index.html")

@app.get("/developers", response_model=list[DeveloperOut])
def developers(db: Session = Depends(get_db), user=Depends(auth.current_user)):
    return db.scalars(select(Developer)).all()

@app.get("/developers/{dev_id}", response_model=DeveloperOut)
def developer(dev_id: int, db: Session = Depends(get_db), user=Depends(auth.current_user)):
    dev = db.get(Developer, dev_id)
    if not dev:
        raise HTTPException(404, "Developer not found")
    return dev

@app.post("/match")
def match(body: MatchIn, db: Session = Depends(get_db), user=Depends(auth.current_user)):
    items = [i.strip()[:100] for i in body.checklist if i.strip()]
    if not items:
        raise HTTPException(422, "Add at least one requirement")
    devs = [DeveloperOut.model_validate(d).model_dump(exclude={"lat", "lng"})
            for d in db.scalars(select(Developer))]
    return ai.match(items, devs)
