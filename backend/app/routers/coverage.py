from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..schemas import CoverageCreate, CoverageRead
from .. import crud

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[CoverageRead])
def list_(db: Session = Depends(get_db)):
    return crud.list_coverage(db)

@router.post("/", response_model=CoverageRead)
def create_(payload: CoverageCreate, db: Session = Depends(get_db)):
    return crud.create_coverage(db, payload.model_dump())
