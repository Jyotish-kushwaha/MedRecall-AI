# patient/service.py

from sqlalchemy.orm import Session
from fastapi import HTTPException

from patient import models, schemas
from auth.models import User
from auth.security import hash_password


def create_patient(db: Session, patient: schemas.PatientCreate, doctor_id: int):
    # 1. Check email not already registered
    existing_user = db.query(User).filter(User.email == patient.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    # 2. Create user account for patient (so they can login)
    new_user = User(
        name     = patient.name,
        email    = patient.email,
        password = hash_password(patient.password),
        role     = "patient"
    )
    db.add(new_user)
    db.flush()  # get new_user.id without committing yet

    # 3. Create patient record linked to this user + doctor
    new_patient = models.Patient(
        user_id   = new_user.id,
        doctor_id = doctor_id,
        name      = patient.name,
        phone     = patient.phone,
        address   = patient.address,
    )
    db.add(new_patient)
    db.commit()
    db.refresh(new_patient)
    return new_patient


def get_patients(db: Session, doctor_id: int):
    return db.query(models.Patient).filter(
        models.Patient.doctor_id == doctor_id
    ).all()