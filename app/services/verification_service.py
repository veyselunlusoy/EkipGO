from sqlalchemy.orm import Session
from app.db import models
from app.biometric.matching import verify_template

class VerificationService:
    @staticmethod
    def verify(db: Session, device_template: bytes):
        # 1:N verification
        templates = db.query(models.FingerprintTemplate).all()
        best_match = None
        highest_score = 0
        
        for t in templates:
            score = verify_template(t.template_data, device_template)
            if score > highest_score:
                highest_score = score
                best_match = t
                
        if highest_score > 70 and best_match:  # threshold 70
            return best_match.employee_id, highest_score
        return None, 0
