from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.biometric.aratek_wrapper import scanner
from app.biometric.config import scanner_config as config
from app.db.models import FingerprintTemplate
from app.services.verification_service import VerificationService
from app.services.attendance_service import AttendanceService

router = APIRouter(prefix="/biometric", tags=["Biometric"])


class EnrollRequest(BaseModel):
    employee_id: int
    finger_index: int


class VerifyRequest(BaseModel):
    device_id: str


def _ensure_device_open():
    if not scanner.initialize():
        raise HTTPException(status_code=503, detail="Aratek SDK baslatilamadi")
    if not scanner.open_device():
        raise HTTPException(status_code=503, detail="Aratek cihazi acilamadi")


def _capture_and_create_template() -> bytes:
    features = []
    for i in range(3):
        raw = scanner.capture_raw()
        if not raw:
            raise HTTPException(
                status_code=503,
                detail=f"Parmak izi yakalanamadi (deneme {i + 1}/3)",
            )
        feature = scanner.extract_feature(finger_pos=0)
        if not feature:
            raise HTTPException(
                status_code=503,
                detail=f"Ozellik cikartilamadi (deneme {i + 1}/3)",
            )
        features.append(feature)

    template = scanner.create_template(features[0], features[1], features[2])
    if not template:
        raise HTTPException(status_code=503, detail="Template olusturulamadi")

    return template


@router.post("/enroll")
def enroll_fingerprint(request: EnrollRequest, db: Session = Depends(get_db)):
    if config.is_template_mode:
        template_data = b"fake_template_data"
        quality_score = 85
    else:
        _ensure_device_open()
        template_data = _capture_and_create_template()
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
    if config.is_template_mode:
        device_template = b"fake_template_data"
    else:
        _ensure_device_open()
        raw = scanner.capture_raw()
        if not raw:
            raise HTTPException(status_code=503, detail="Parmak izi yakalanamadi")
        device_template = scanner.extract_feature(finger_pos=0)
        if not device_template:
            raise HTTPException(status_code=503, detail="Ozellik cikartilamadi")

    employee_id, match_score = VerificationService.verify(db, device_template)
    if not employee_id:
        return {"status": "no_match", "match_score": match_score}

    AttendanceService.log_attendance(db, employee_id, request.device_id, match_score)
    return {"status": "success", "employee_id": employee_id, "match_score": match_score}
