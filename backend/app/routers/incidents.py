from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..schemas import IncidentCreate, IncidentRead
from .. import crud

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[IncidentRead])
def list_(db: Session = Depends(get_db)):
    return crud.list_incidents(db)

@router.post("/", response_model=IncidentRead)
def create_(payload: IncidentCreate, db: Session = Depends(get_db)):
    return crud.create_incident(db, payload.model_dump())
