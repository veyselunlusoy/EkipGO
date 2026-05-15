from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.db.database import get_db

router = APIRouter(prefix="/biometric", tags=["Biometric"])

class EnrollRequest(BaseModel):
    employee_id: int
    finger_index: int

class VerifyRequest(BaseModel):
    device_id: str

@router.post("/enroll")
def enroll_fingerprint(request: EnrollRequest, db: Session = Depends(get_db)):
    # This would trigger websocket or long polling for capture
    return {"message": "Enrollment initiated. Please place finger on scanner."}

@router.post("/verify")
def verify_fingerprint(request: VerifyRequest, db: Session = Depends(get_db)):
    # Simulates verification
    return {"status": "success", "employee_id": 1, "match_score": 85.5}
