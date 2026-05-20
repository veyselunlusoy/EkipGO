import os
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.biometric.aratek_wrapper import scanner
from app.db.models import FingerprintTemplate
from app.services.verification_service import VerificationService
from app.services.attendance_service import AttendanceService

router = APIRouter(prefix="/biometric", tags=["Biometric"])

class EnrollRequest(BaseModel):
    employee_id: int
    finger_index: int

class VerifyRequest(BaseModel):
    device_id: str


def _mode() -> str:
    return os.getenv("BIOMETRIC_MODE", "real").lower()

@router.post("/enroll")
def enroll_fingerprint(request: EnrollRequest, db: Session = Depends(get_db)):
    if _mode() == "template":
        template_data = b"fake_template_data"
        quality_score = 85
    else:
        if not scanner.initialize():
            raise HTTPException(status_code=503, detail="Aratek SDK could not initialize")
        if not scanner.open_device():
            raise HTTPException(status_code=503, detail="Aratek device could not be opened")
        image = scanner.capture()
        template_data = scanner.create_template(image)
        quality_score = 85

    template = FingerprintTemplate(
        employee_id=request.employee_id,
        finger_index=request.finger_index,
        template_data=template_data,
        quality_score=quality_score,
    )
    db.add(template)
    db.commit()
    db.refresh(template)
    return {"status": "success", "template_id": template.id, "quality_score": quality_score}

@router.post("/verify")
def verify_fingerprint(request: VerifyRequest, db: Session = Depends(get_db)):
    if _mode() == "template":
        device_template = b"fake_template_data"
    else:
        if not scanner.initialize():
            raise HTTPException(status_code=503, detail="Aratek SDK could not initialize")
        if not scanner.open_device():
            raise HTTPException(status_code=503, detail="Aratek device could not be opened")
        image = scanner.capture()
        device_template = scanner.create_template(image)

    employee_id, match_score = VerificationService.verify(db, device_template)
    if not employee_id:
        return {"status": "no_match", "match_score": match_score}

    AttendanceService.log_attendance(db, employee_id, request.device_id, match_score)
    return {"status": "success", "employee_id": employee_id, "match_score": match_score}
