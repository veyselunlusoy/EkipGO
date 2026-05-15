from sqlalchemy.orm import Session
from app.db import models

def get_employee(db: Session, employee_id: int):
    return db.query(models.Employee).filter(models.Employee.id == employee_id).first()

def get_employee_by_no(db: Session, employee_no: str):
    return db.query(models.Employee).filter(models.Employee.employee_no == employee_no).first()

def create_employee(db: Session, emp_data: dict):
    db_emp = models.Employee(**emp_data)
    db.add(db_emp)
    db.commit()
    db.refresh(db_emp)
    return db_emp
