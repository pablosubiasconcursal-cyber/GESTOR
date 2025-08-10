from sqlalchemy.orm import Session
from . import models

def list_employees(db: Session):
    return db.query(models.Employee).all()

def create_employee(db: Session, data: dict):
    obj = models.Employee(**data)
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

def list_shifts(db: Session):
    return db.query(models.Shift).all()

def create_shift(db: Session, data: dict):
    obj = models.Shift(**data)
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

def list_coverage(db: Session):
    return db.query(models.CoverageNeed).all()

def create_coverage(db: Session, data: dict):
    obj = models.CoverageNeed(**data)
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

def list_incidents(db: Session):
    return db.query(models.Incident).all()

def create_incident(db: Session, data: dict):
    obj = models.Incident(**data)
    db.add(obj); db.commit(); db.refresh(obj)
    return obj
