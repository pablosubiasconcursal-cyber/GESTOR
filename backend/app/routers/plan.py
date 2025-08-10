import uuid
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..schemas import PlanRunRequest, PlanResult
from .. import models
from ..optimizer.solver import greedy_plan

router = APIRouter()
PLANS = {}

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/run", response_model=PlanResult)
def run_plan(payload: PlanRunRequest, db: Session = Depends(get_db)):
    if payload.mode != "greedy":
        raise HTTPException(status_code=400, detail="Solo 'greedy' en este MVP")
    assignments, metrics, conflicts = greedy_plan(db, models, payload.start_date, payload.end_date)
    plan_id = str(uuid.uuid4())
    for a in assignments:
        a["plan_id"] = plan_id
    PLANS[plan_id] = {"assignments": assignments, "metrics": metrics, "conflicts": conflicts}
    return {"plan_id": plan_id, **PLANS[plan_id]}

@router.get("/{plan_id}", response_model=PlanResult)
def get_plan(plan_id: str):
    p = PLANS.get(plan_id)
    if not p:
        raise HTTPException(status_code=404, detail="Plan no encontrado")
    return {"plan_id": plan_id, **p}