from pydantic import BaseModel, Field
from typing import List, Dict

class EmployeeCreate(BaseModel):
    name: str
    role: str = ""
    team: str = ""
    skills: Dict = Field(default_factory=dict)
    weekly_hours: int = 40
    preferences: Dict = Field(default_factory=dict)
    seniority: int = 0

class EmployeeRead(EmployeeCreate):
    id: int
    class Config:
        from_attributes = True

class ShiftCreate(BaseModel):
    label: str
    start_time: str
    end_time: str
    type: str = "standard"
    break_min: int = 0
    hours: int = 8

class ShiftRead(ShiftCreate):
    id: int
    class Config:
        from_attributes = True

class CoverageCreate(BaseModel):
    date: str
    slot: str
    team: str = ""
    min_people: int = 1
    required_skills: Dict = Field(default_factory=dict)

class CoverageRead(CoverageCreate):
    id: int
    class Config:
        from_attributes = True

class IncidentCreate(BaseModel):
    employee_id: int
    type: str
    start_date: str
    end_date: str
    justified: bool = True

class IncidentRead(IncidentCreate):
    id: int
    class Config:
        from_attributes = True

class PlanRunRequest(BaseModel):
    start_date: str
    end_date: str
    mode: str = "greedy"

class PlanResult(BaseModel):
    plan_id: str
    assignments: List[dict]
    metrics: dict
    conflicts: List[str]
