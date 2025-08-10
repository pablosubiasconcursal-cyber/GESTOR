from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer, ForeignKey, JSON, Boolean
from .database import Base

class Employee(Base):
    __tablename__ = "employees"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String, index=True)
    role: Mapped[str] = mapped_column(String, default="")
    team: Mapped[str] = mapped_column(String, default="")
    skills: Mapped[dict] = mapped_column(JSON, default=dict)
    weekly_hours: Mapped[int] = mapped_column(Integer, default=40)
    preferences: Mapped[dict] = mapped_column(JSON, default=dict)
    seniority: Mapped[int] = mapped_column(Integer, default=0)

class Shift(Base):
    __tablename__ = "shifts"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    label: Mapped[str] = mapped_column(String, index=True)
    start_time: Mapped[str] = mapped_column(String)
    end_time: Mapped[str] = mapped_column(String)
    type: Mapped[str] = mapped_column(String, default="standard")
    break_min: Mapped[int] = mapped_column(Integer, default=0)
    hours: Mapped[int] = mapped_column(Integer, default=8)

class CoverageNeed(Base):
    __tablename__ = "coverage_needs"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    date: Mapped[str] = mapped_column(String, index=True)
    slot: Mapped[str] = mapped_column(String, index=True)
    team: Mapped[str] = mapped_column(String, default="")
    min_people: Mapped[int] = mapped_column(Integer, default=1)
    required_skills: Mapped[dict] = mapped_column(JSON, default=dict)

class Incident(Base):
    __tablename__ = "incidents"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    employee_id: Mapped[int] = mapped_column(Integer, ForeignKey("employees.id"))
    type: Mapped[str] = mapped_column(String)
    start_date: Mapped[str] = mapped_column(String)
    end_date: Mapped[str] = mapped_column(String)
    justified: Mapped[bool] = mapped_column(Boolean, default=True)

class Assignment(Base):
    __tablename__ = "assignments"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    plan_id: Mapped[str] = mapped_column(String, index=True)
    date: Mapped[str] = mapped_column(String, index=True)
    slot: Mapped[str] = mapped_column(String, index=True)
    employee_id: Mapped[int] = mapped_column(Integer)
    shift_id: Mapped[int] = mapped_column(Integer)
    source: Mapped[str] = mapped_column(String, default="auto")
