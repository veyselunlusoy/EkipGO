from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
from datetime import datetime
from app.db.database import get_db
from app.db.models import AttendanceLog

router = APIRouter(prefix="/attendance", tags=["Attendance"])

class AttendanceResponse(BaseModel):
    id: int
    employee_id: int
    event_type: str
    verified_at: datetime
    match_score: float | None

    class Config:
        orm_mode = True

@router.get("/today", response_model=List[AttendanceResponse])
def get_today_attendance(db: Session = Depends(get_db)):
    today = datetime.utcnow().date()
    # Simple filter for today
    logs = db.query(AttendanceLog).all()
    return logs

@router.get("/report")
def get_report(db: Session = Depends(get_db)):
    # Group by employee, calculate hours etc
    return {"message": "Attendance report not fully implemented yet."}
