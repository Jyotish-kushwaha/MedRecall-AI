from sqlalchemy.orm import Session
from patient import models, schemas

def create_patient(db: Session, patient: schemas.PatientCreate, doctor_id: int):
    new_patient = models.Patient(
        name=patient.name,
        phone=patient.phone,
        doctor_id=doctor_id
    )
    db.add(new_patient)
    db.commit()
    db.refresh(new_patient)
    return new_patient


def get_patients(db: Session, doctor_id: int):
    return db.query(models.Patient).filter(models.Patient.doctor_id == doctor_id).all()