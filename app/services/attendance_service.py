from sqlalchemy.orm import Session
from app.db import models
from datetime import datetime

class AttendanceService:
    @staticmethod
    def log_attendance(db: Session, employee_id: int, device_id: str, match_score: float):
        # determine event type based on last log
        # simplified logic
        event_type = "check-in" 
        
        log = models.AttendanceLog(
            employee_id=employee_id,
            device_id=device_id,
            event_type=event_type,
            match_score=match_score,
            verified_at=datetime.utcnow()
        )
        db.add(log)
        db.commit()
        db.refresh(log)
        return log
