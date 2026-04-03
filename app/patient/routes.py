# patient/routes.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr

from db.deps import get_db
from core.deps import require_patient
from patient.schemas import PatientMe
from patient.models import Patient
from auth.models import User
from visits.models import Prescription, Visit

router = APIRouter(prefix="/patients", tags=["Patients"])


# ── My profile ────────────────────────────────────────────────────

@router.get("/me", response_model=PatientMe)
def get_me(patient=Depends(require_patient)):
    """Patient sees their own profile."""
    return patient


# ── My prescriptions ──────────────────────────────────────────────

@router.get("/my-prescriptions")
def get_my_prescriptions(
    db: Session = Depends(get_db),
    current_user=Depends(require_patient)
):
    """
    Patient sees all their own prescriptions.
    Uses user_id to find the patient record, then joins visits.
    """
    # find patient record using logged-in user's id
    patient = db.query(Patient).filter(
        Patient.user_id == current_user.id
    ).first()

    if not patient:
        raise HTTPException(status_code=404, detail="Patient profile not found")

    prescriptions = (
        db.query(Prescription)
        .join(Visit, Prescription.visit_id == Visit.id)
        .filter(Visit.patient_id == patient.id)
        .order_by(Visit.date.desc())
        .all()
    )
    return prescriptions


# ── My doctor ─────────────────────────────────────────────────────

class DoctorInfo(BaseModel):
    id    : int
    name  : str
    email : EmailStr

    class Config:
        from_attributes = True


@router.get("/my-doctor", response_model=DoctorInfo)
def get_my_doctor(
    db: Session = Depends(get_db),
    current_user=Depends(require_patient)
):
    """Patient sees their doctor's name and email."""
    patient = db.query(Patient).filter(
        Patient.user_id == current_user.id
    ).first()

    if not patient:
        raise HTTPException(status_code=404, detail="Patient profile not found")

    doctor = db.query(User).filter(User.id == patient.doctor_id).first()

    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")

    return doctor