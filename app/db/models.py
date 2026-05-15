from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float, LargeBinary
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    employee_no = Column(String(50), unique=True, index=True, nullable=False)
    department = Column(String(100))
    created_at = Column(DateTime, default=datetime.utcnow)

    templates = relationship("FingerprintTemplate", back_populates="employee", cascade="all, delete-orphan")
    attendance_logs = relationship("AttendanceLog", back_populates="employee", cascade="all, delete-orphan")

class FingerprintTemplate(Base):
    __tablename__ = "fingerprint_templates"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"))
    finger_index = Column(Integer, nullable=False)
    template_data = Column(LargeBinary, nullable=False)
    quality_score = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)

    employee = relationship("Employee", back_populates="templates")

class AttendanceLog(Base):
    __tablename__ = "attendance_logs"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"))
    device_id = Column(String(100), default="A600")
    event_type = Column(String(50)) # 'check-in', 'check-out'
    verified_at = Column(DateTime, default=datetime.utcnow)
    match_score = Column(Float)

    employee = relationship("Employee", back_populates="attendance_logs")
