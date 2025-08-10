from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..schemas import EmployeeCreate, EmployeeRead
from .. import crud

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[EmployeeRead])
def list_(db: Session = Depends(get_db)):
    return crud.list_employees(db)

@router.post("/", response_model=EmployeeRead)
def create_(payload: EmployeeCreate, db: Session = Depends(get_db)):
    return crud.create_employee(db, payload.model_dump())
