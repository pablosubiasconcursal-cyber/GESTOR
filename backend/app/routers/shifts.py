from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..schemas import ShiftCreate, ShiftRead
from .. import crud

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[ShiftRead])
def list_(db: Session = Depends(get_db)):
    return crud.list_shifts(db)

@router.post("/", response_model=ShiftRead)
def create_(payload: ShiftCreate, db: Session = Depends(get_db)):
    return crud.create_shift(db, payload.model_dump())
